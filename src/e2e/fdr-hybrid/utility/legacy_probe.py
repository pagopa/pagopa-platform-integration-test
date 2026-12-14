"""Read-only probe of the FDR1 legacy EC reads (nodeForPa) for the fdr-hybrid suite.

Usage, from the repository root (plan §3.6, Brief EA-1)::

    python src\\e2e\\fdr-hybrid\\utility\\legacy_probe.py --url-candidate {wsdl,wisp} \\
        --content-type {xml,text} [--max-flows N]

What it does, at most:

1. ONE ``nodoChiediElencoFlussiRendicontazione`` call for the configured PSP/EC
   pair (``identificativoDominio`` = ``global_configuration.organization``,
   ``identificativoPSP`` = ``global_configuration.psp``);
2. only if that list response is usable (HTTP 200, parse ``ok``, no fault),
   up to ``--max-flows`` (default 2, allowed 0..2)
   ``nodoChiediFlussoRendicontazione`` calls for flows already in the list
   whose ``dataOraFlusso`` date is before today (UTC).

No retries, no writes. A transport error on a flow call stops further calls.

Flow selection (diagnostic only, deterministic): the raw ``dataOraFlusso`` is
read as ``YYYY-MM-DDThh:mm:ss[.fff][Z|+hh:mm|-hh:mm]``; with an offset/``Z`` it
is converted to UTC just for this selection, without offset the written date is
used as is (no timezone assumption). Unparsable values, empty ids and dates not
before today (UTC) are excluded; duplicated ids are requested once. Eligible
flows are ordered by date (most recent first), then by flow id, then by list
position, and the first ``--max-flows`` are requested.

Configuration: ``load_configurations(<suite folder>)`` (``TARGET_ENV``,
``SECRETS_RESOLVER``; imported lazily because ``src.conf.configuration``
disables urllib3 warnings at import), keys read case-insensitively. Used keys:
``soap_ec.url_candidates.{wsdl,wisp}``, ``soap_ec.timeout``,
``soap_ec.verify_ssl``, ``soap_ec.extra_headers`` (with
``Ocp-Apim-Subscription-Key``), ``soap_ec.raw_headers`` (optional; its
Content-Type is replaced by ``--content-type``; ``soapAction`` is refused),
``soap_ec.intermediary``, ``soap_ec.station``, ``soap_ec.password``,
``global_configuration.psp``, ``global_configuration.organization``. Every used
value must be present, non-empty, not ``PLACEHOLDER`` and not an unresolved
``$name`` (a resolved secret that itself looks like ``$name`` is rejected too).

Output: one JSON line per call on stdout with only the allowed diagnostic
fields (never bodies, passwords, keys or the full ``xmlRendicontazione``);
errors as one JSON line on stderr. Every line also goes through
``obfuscate_secrets`` with password and key as extra secrets.

Exit codes:

- ``0`` (``EXIT_OK``): probe completed; every call returned the expected
  ``...Risposta`` (an application fault is a result; flow decoding/XSD
  anomalies are reported results);
- ``1`` (``EXIT_CALL_FAILURE``): at least one transport error or a response not
  readable as ``...Risposta`` (``not-xml``, ``soap-fault``,
  ``missing-response-element``, ``invalid-content``); the line is printed anyway;
- ``2`` (``EXIT_USAGE_OR_CONFIG``): usage or configuration error, no call made.

Flow content diagnostics (base64, gzip/zip with a decompressed size limit, safe
lxml parsing without DTD/entities/network, XSD validation) are deliberately
PRIVATE and minimal here: M07 (``legacy_flow_xml.py``) may consolidate them.

Import side effect: the only one is the idempotent ``sys.path`` bootstrap below
(repository root and this utility folder, each added only if absent), the same
pattern as ``src/api/auth-service/steps/auth_service_steps.py`` and the unit-test
conftest, needed when the file is run as a script from the repository root.
"""

from __future__ import annotations

import sys
from pathlib import Path

_UTILITY_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _UTILITY_DIR.parents[3]
for _bootstrap_path in (str(_REPO_ROOT), str(_UTILITY_DIR)):
    if _bootstrap_path not in sys.path:
        sys.path.insert(0, _bootstrap_path)

import argparse  # noqa: E402
import base64  # noqa: E402
import binascii  # noqa: E402
import io  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import os  # noqa: E402
import re  # noqa: E402
import zipfile  # noqa: E402
import zlib  # noqa: E402
from dataclasses import dataclass, field  # noqa: E402
from datetime import date, datetime, timedelta, timezone  # noqa: E402
from typing import Any, Callable, Dict, List, Mapping, NamedTuple, Optional, Sequence, TextIO, Tuple  # noqa: E402
from urllib.parse import urlsplit  # noqa: E402

from lxml import etree  # noqa: E402

from legacy_soap import (  # noqa: E402
    FLOW_OPERATION,
    GATEWAY_KEY_HEADER,
    LIST_OPERATION,
    EcCredentials,
    FlowListEntry,
    FlowListResponse,
    FlowResponse,
    LegacyResponse,
    LegacySoapTransportError,
    ParseOutcome,
    Sender,
    describe_endpoint,
    is_usable_response,
    obfuscate_secrets,
    request_flow,
    request_flow_list,
    validate_password,
    validate_text35,
)
from src.utility.soap.soap_raw_client import send_raw_soap_request  # noqa: E402

SUITE_DIR = _UTILITY_DIR.parent
XSD_PATH = SUITE_DIR / "contracts" / "xsd-common" / "FlussoRiversamento_1_0_5.xsd"

EXIT_OK = 0
EXIT_CALL_FAILURE = 1
EXIT_USAGE_OR_CONFIG = 2

URL_CANDIDATES = ("wsdl", "wisp")
CONTENT_TYPES: Mapping[str, str] = {"xml": "application/xml", "text": "text/xml; charset=utf-8"}
DEFAULT_MAX_FLOWS = 2
MAX_FLOWS_LIMIT = 2
SIZE_NOT_AVAILABLE = "non disponibile"
MAX_DECOMPRESSED_BYTES = 10 * 1024 * 1024
MAX_LISTED_DATETIMES = 10
MAX_DATE_VALUES = 5
MAX_TEXT = 300
MAX_XSD_ERROR = 200

DATE_ELEMENTS = ("dataOraFlusso", "dataRegolamento", "dataEsitoSingoloPagamento")

_PLACEHOLDER = "PLACEHOLDER"
_UNRESOLVED_SECRET = re.compile(r"\$[A-Za-z0-9_-]+")
_MAX_FLOWS_TEXT = re.compile(r"-?[0-9]+")
_SECRET_NAME_IN_ERROR = re.compile(r"Secret '([A-Za-z0-9_-]+)'")
_SAFE_TOKEN = re.compile(r"[^A-Za-z0-9_.-]")
_DATETIME = re.compile(
    r"(?P<y>[0-9]{4})-(?P<mo>[0-9]{2})-(?P<d>[0-9]{2})"
    r"T(?P<h>[0-9]{2}):(?P<mi>[0-9]{2}):(?P<s>[0-9]{2})(?:\.[0-9]+)?"
    r"(?P<tz>Z|[+-][0-9]{2}:[0-9]{2})?"
)

ConfigLoader = Callable[[], Any]


# --------------------------------------------------------------------------
# Command line
# --------------------------------------------------------------------------


class _UsageError(Exception):
    """Command-line usage error (exit 2, no call)."""


class _ParserExit(Exception):
    """argparse asked to exit (help); carries the exit status."""

    def __init__(self, status: int) -> None:
        """Store the requested exit status."""
        super().__init__(status)
        self.status = status


class _ArgumentParser(argparse.ArgumentParser):
    """ArgumentParser that never exits the process nor writes to sys.stderr."""

    def __init__(self, *args: Any, probe_out: TextIO, **kwargs: Any) -> None:
        """Remember the stream used for help output."""
        super().__init__(*args, **kwargs)
        self._probe_out = probe_out

    def error(self, message: str) -> None:  # type: ignore[override]
        """Raise a usage error instead of printing and exiting."""
        raise _UsageError(message)

    def exit(self, status: int = 0, message: Optional[str] = None) -> None:  # type: ignore[override]
        """Raise instead of terminating the interpreter."""
        raise _ParserExit(status)

    def print_help(self, file: Optional[TextIO] = None) -> None:
        """Write help to the injected output stream."""
        super().print_help(file if file is not None else self._probe_out)

    def print_usage(self, file: Optional[TextIO] = None) -> None:
        """Write usage to the injected output stream."""
        super().print_usage(file if file is not None else self._probe_out)


def _max_flows(text: str) -> int:
    """argparse type for --max-flows: an integer between 0 and MAX_FLOWS_LIMIT."""
    candidate = text.strip()
    if not _MAX_FLOWS_TEXT.fullmatch(candidate):
        raise argparse.ArgumentTypeError(f"must be an integer between 0 and {MAX_FLOWS_LIMIT}")
    value = int(candidate)
    if not 0 <= value <= MAX_FLOWS_LIMIT:
        raise argparse.ArgumentTypeError(f"must be an integer between 0 and {MAX_FLOWS_LIMIT}")
    return value


def _parse_args(argv: Sequence[str], out: TextIO) -> argparse.Namespace:
    """Parse the command line; raises _UsageError or _ParserExit."""
    parser = _ArgumentParser(
        prog="legacy_probe.py",
        description="Read-only probe of the FDR1 legacy EC reads (nodeForPa).",
        allow_abbrev=False,
        probe_out=out,
    )
    parser.add_argument("--url-candidate", required=True, choices=URL_CANDIDATES)
    parser.add_argument("--content-type", required=True, choices=tuple(CONTENT_TYPES))
    parser.add_argument("--max-flows", type=_max_flows, default=DEFAULT_MAX_FLOWS)
    return parser.parse_args(list(argv))


# --------------------------------------------------------------------------
# Configuration
# --------------------------------------------------------------------------


class _ConfigError(Exception):
    """Invalid configuration value: carries the key path and a value-free detail."""

    def __init__(self, key: str, detail: str) -> None:
        """Store key path and detail."""
        super().__init__(f"{key}: {detail}")
        self.key = key
        self.detail = detail


@dataclass(frozen=True)
class _ProbeSettings:
    """Validated probe inputs; secrets are hidden from repr."""

    candidate: str
    content_type: str
    url: str
    organization: str
    psp: str
    credentials: EcCredentials
    service_config: Mapping[str, Any] = field(repr=False)


def _default_config_loader() -> Any:
    """Load ``<TARGET_ENV>.yaml`` of the suite with the shared loader (lazy import)."""
    from src.conf.configuration import load_configurations

    return load_configurations(str(SUITE_DIR))


def _as_mapping(node: Any) -> Optional[Mapping[str, Any]]:
    """Return ``node`` as a Mapping (``to_dict()`` supported) or None."""
    if node is None:
        return None
    to_dict = getattr(node, "to_dict", None)
    if callable(to_dict):
        node = to_dict()
    return node if isinstance(node, Mapping) else None


def _get(node: Any, key: str) -> Any:
    """Read ``key`` case-insensitively from a Mapping/Dynaconf node; None if absent."""
    mapping = _as_mapping(node)
    if mapping is None:
        return None
    if key in mapping:
        return mapping[key]
    for configured, value in mapping.items():
        if isinstance(configured, str) and configured.lower() == key.lower():
            return value
    return None


def _require_text(value: Any, key: str) -> str:
    """Return a usable string value or raise _ConfigError (value never shown)."""
    if value is None:
        raise _ConfigError(key, "valore assente")
    if not isinstance(value, str):
        raise _ConfigError(key, f"deve essere una stringa (trovato {type(value).__name__})")
    stripped = value.strip()
    if stripped == "":
        raise _ConfigError(key, "valore vuoto")
    if stripped.upper() == _PLACEHOLDER:
        raise _ConfigError(key, "valore segnaposto non disponibile")
    if _UNRESOLVED_SECRET.fullmatch(stripped):
        raise _ConfigError(key, "segreto non risolto")
    return value


def _require_section(node: Any, key: str, path: str) -> Mapping[str, Any]:
    """Return a configuration section as Mapping or raise _ConfigError."""
    section = _as_mapping(_get(node, key))
    if section is None:
        raise _ConfigError(path, "sezione assente o non valida")
    return section


def _check_url(url: str, key: str) -> None:
    """Require an http(s) URL with host, without user info, query or fragment."""
    try:
        parts = urlsplit(url.strip())
        host = parts.hostname
    except ValueError:
        raise _ConfigError(key, "URL non valido") from None
    if parts.scheme not in ("http", "https") or not host:
        raise _ConfigError(key, "URL non valido: servono schema http(s) e host")
    if parts.username is not None or parts.password is not None or parts.query or parts.fragment:
        raise _ConfigError(key, "URL non ammesso: niente credenziali, query o frammento")


def _validated(validator: Callable[..., str], key: str, *args: Any) -> str:
    """Run a legacy_soap validator and map its ValueError to _ConfigError."""
    try:
        return validator(*args)
    except ValueError as exc:
        raise _ConfigError(key, str(exc)) from None


def _read_settings(config: Any, candidate: str, content_type: str, secrets: List[str]) -> _ProbeSettings:
    """Validate every configuration value the probe uses; collects secrets early.

    ``secrets`` receives the password and the gateway key as soon as they are
    read, so that any later message can be masked. Raises _ConfigError.
    """
    soap_ec = _require_section(config, "soap_ec", "soap_ec")
    candidates = _require_section(soap_ec, "url_candidates", "soap_ec.url_candidates")
    url_key = f"soap_ec.url_candidates.{candidate}"
    url = _require_text(_get(candidates, candidate), url_key)
    _check_url(url, url_key)

    timeout = _get(soap_ec, "timeout")
    if (
        isinstance(timeout, bool)
        or not isinstance(timeout, (int, float))
        or not math.isfinite(timeout)
        or timeout <= 0
    ):
        raise _ConfigError("soap_ec.timeout", "deve essere un numero di secondi maggiore di 0")
    verify_ssl = _get(soap_ec, "verify_ssl")
    if not isinstance(verify_ssl, bool):
        raise _ConfigError("soap_ec.verify_ssl", "deve essere un booleano")

    extra = _require_section(soap_ec, "extra_headers", "soap_ec.extra_headers")
    extra_headers: Dict[str, str] = {}
    gateway_key: Optional[str] = None
    for name, value in extra.items():
        if not isinstance(name, str) or name.strip() == "":
            raise _ConfigError("soap_ec.extra_headers", "nome di header non valido")
        is_key = name.lower() == GATEWAY_KEY_HEADER.lower()
        if is_key and isinstance(value, str) and value:
            secrets.append(value)
        extra_headers[name] = _require_text(value, f"soap_ec.extra_headers.{name}")
        if is_key:
            gateway_key = value
    if gateway_key is None:
        raise _ConfigError(f"soap_ec.extra_headers.{GATEWAY_KEY_HEADER}", "valore assente")

    raw_node = _get(soap_ec, "raw_headers")
    raw = {} if raw_node is None else _as_mapping(raw_node)
    if raw is None:
        raise _ConfigError("soap_ec.raw_headers", "sezione non valida")
    raw_headers: Dict[str, str] = {}
    for name, value in raw.items():
        if not isinstance(name, str) or name.strip() == "":
            raise _ConfigError("soap_ec.raw_headers", "nome di header non valido")
        if name.lower() == "soapaction":
            raise _ConfigError(
                f"soap_ec.raw_headers.{name}", "non ammesso: la SOAPAction e' il nome dell'operazione"
            )
        if name.lower() == "content-type":
            continue
        raw_headers[name] = _require_text(value, f"soap_ec.raw_headers.{name}")
    raw_headers["Content-Type"] = CONTENT_TYPES[content_type]

    intermediary = _validated(
        validate_text35, "soap_ec.intermediary", "soap_ec.intermediary",
        _require_text(_get(soap_ec, "intermediary"), "soap_ec.intermediary"),
    )
    station = _validated(
        validate_text35, "soap_ec.station", "soap_ec.station",
        _require_text(_get(soap_ec, "station"), "soap_ec.station"),
    )
    password_value = _get(soap_ec, "password")
    if isinstance(password_value, str) and password_value:
        secrets.append(password_value)
    password = _validated(
        validate_password, "soap_ec.password",
        _require_text(password_value, "soap_ec.password"), "soap_ec.password",
    )

    global_conf = _require_section(config, "global_configuration", "global_configuration")
    psp = _validated(
        validate_text35, "global_configuration.psp", "global_configuration.psp",
        _require_text(_get(global_conf, "psp"), "global_configuration.psp"),
    )
    organization = _validated(
        validate_text35, "global_configuration.organization", "global_configuration.organization",
        _require_text(_get(global_conf, "organization"), "global_configuration.organization"),
    )

    service_config = {
        "url": url,
        "timeout": timeout,
        "verify_ssl": verify_ssl,
        "extra_headers": extra_headers,
        "raw_headers": raw_headers,
    }
    return _ProbeSettings(
        candidate=candidate,
        content_type=CONTENT_TYPES[content_type],
        url=url,
        organization=organization,
        psp=psp,
        credentials=EcCredentials(intermediary=intermediary, station=station, password=password),
        service_config=service_config,
    )


def _loader_error(exc: BaseException) -> Tuple[Optional[str], str]:
    """Return (key, detail) for a loader failure without echoing its message."""
    if isinstance(exc, FileNotFoundError):
        target = _SAFE_TOKEN.sub("", os.getenv("TARGET_ENV", "uat").lower())[:20]
        return None, f"file di configurazione della suite non trovato ({target}.yaml)"
    match = _SECRET_NAME_IN_ERROR.search(str(exc))
    if match:
        return match.group(1), "segreto non risolto"
    return None, "caricamento della configurazione fallito"


# --------------------------------------------------------------------------
# Output
# --------------------------------------------------------------------------


def _short(value: Optional[str], limit: int = MAX_TEXT) -> Optional[str]:
    """Truncate a server-provided text for output (None stays None)."""
    if value is None:
        return None
    return value if len(value) <= limit else value[:limit] + "..."


def _emit(stream: TextIO, record: Mapping[str, Any], secrets: Sequence[str]) -> None:
    """Write one JSON line, masked with ``obfuscate_secrets`` (defence in depth)."""
    line = json.dumps(record, ensure_ascii=True, sort_keys=True)
    stream.write(obfuscate_secrets(line, tuple(secrets)) + "\n")


def _emit_error(
    stream: TextIO,
    kind: str,
    detail: str,
    secrets: Sequence[str],
    key: Optional[str] = None,
    exception: Optional[str] = None,
) -> None:
    """Write one JSON error line on stderr (no values, no secrets)."""
    _emit(stream, {"error": kind, "key": key, "detail": detail, "exception": exception}, secrets)


def _base_record(call: str, operation: str, settings: _ProbeSettings) -> Dict[str, Any]:
    """Return the fields common to every call line, with neutral values."""
    return {
        "call": call,
        "operation": operation,
        "candidate": settings.candidate,
        "content_type": settings.content_type,
        "endpoint": describe_endpoint(settings.url),
        "http_status": None,
        "size": SIZE_NOT_AVAILABLE,
        "parse_outcome": None,
        "parse_detail": None,
        "fault_code": None,
        "fault_string": None,
        "soap_faultcode": None,
        "soap_faultstring": None,
        "transport_error": None,
        "transport_cause": None,
    }


def _list_record(settings: _ProbeSettings) -> Dict[str, Any]:
    """Return an empty list-call line."""
    record = _base_record("list", LIST_OPERATION, settings)
    record.update(
        {
            "list_present": None,
            "tot_restituiti": None,
            "entries_count": None,
            "first_flow_id": None,
            "last_flow_id": None,
            "data_ora_flusso_values": None,
        }
    )
    return record


def _flow_record(settings: _ProbeSettings, flow_id: str) -> Dict[str, Any]:
    """Return an empty flow-call line for the requested flow id."""
    record = _base_record("flow", FLOW_OPERATION, settings)
    record.update(
        {
            "flow_id": flow_id,
            "base64_length": None,
            "compression": None,
            "decode_detail": None,
            "xml_root_namespace": None,
            "xml_root_name": None,
            "versione_oggetto": None,
            "dates": None,
            "xsd_valid": None,
            "xsd_error": None,
        }
    )
    return record


def _fill_transport_error(record: Dict[str, Any], exc: LegacySoapTransportError) -> None:
    """Record a transport failure by exception type names only."""
    record["transport_error"] = exc.original_type
    record["transport_cause"] = exc.cause_type


def _fill_response(record: Dict[str, Any], response: LegacyResponse) -> None:
    """Record status, size, parse outcome and faults of a response."""
    record["http_status"] = response.http_status
    record["size"] = response.content_length if response.content_length is not None else SIZE_NOT_AVAILABLE
    record["parse_outcome"] = response.parse_outcome.value
    record["parse_detail"] = response.parse_detail
    if response.fault is not None:
        record["fault_code"] = _short(response.fault.fault_code)
        record["fault_string"] = _short(response.fault.fault_string)
    if response.soap_fault is not None:
        record["soap_faultcode"] = _short(response.soap_fault.faultcode)
        record["soap_faultstring"] = _short(response.soap_fault.faultstring)


def _fill_list(record: Dict[str, Any], response: FlowListResponse) -> None:
    """Record list presence, total, first/last id and raw datetimes (limited)."""
    record["list_present"] = response.list_present
    record["tot_restituiti"] = response.tot_restituiti
    record["entries_count"] = len(response.entries)
    if response.entries:
        record["first_flow_id"] = _short(response.entries[0].flow_id)
        record["last_flow_id"] = _short(response.entries[-1].flow_id)
    record["data_ora_flusso_values"] = [
        _short(entry.flow_datetime_raw, 64) for entry in response.entries[:MAX_LISTED_DATETIMES]
    ]


# --------------------------------------------------------------------------
# Flow selection
# --------------------------------------------------------------------------


def _entry_date(raw: str) -> Optional[date]:
    """Return the date used for selection, or None when not parsable.

    With ``Z``/offset the instant is converted to UTC; without offset the
    written date is used as is (no timezone assumption).
    """
    match = _DATETIME.fullmatch(raw.strip())
    if match is None:
        return None
    try:
        written = datetime(
            int(match["y"]), int(match["mo"]), int(match["d"]),
            int(match["h"]), int(match["mi"]), int(match["s"]),
        )
        zone = match["tz"]
        if zone is None:
            return written.date()
        if zone == "Z":
            offset = timedelta(0)
        else:
            sign = -1 if zone[0] == "-" else 1
            offset = sign * timedelta(hours=int(zone[1:3]), minutes=int(zone[4:6]))
        return written.replace(tzinfo=timezone(offset)).astimezone(timezone.utc).date()
    except (ValueError, OverflowError):
        return None


def _select_flow_ids(entries: Sequence[FlowListEntry], today: date, limit: int) -> List[str]:
    """Pick up to ``limit`` distinct flow ids dated before ``today`` (see module doc)."""
    eligible: List[Tuple[date, str, int]] = []
    seen = set()
    for position, entry in enumerate(entries):
        if entry.flow_id == "" or entry.flow_id in seen:
            continue
        entry_day = _entry_date(entry.flow_datetime_raw)
        if entry_day is None or entry_day >= today:
            continue
        seen.add(entry.flow_id)
        eligible.append((entry_day, entry.flow_id, position))
    eligible.sort(key=lambda item: (-item[0].toordinal(), item[1], item[2]))
    return [flow_id for _, flow_id, _ in eligible[:limit]]


# --------------------------------------------------------------------------
# Private flow content diagnostics (M07 may consolidate them)
# --------------------------------------------------------------------------


class _FlowDiagnosis(NamedTuple):
    """Diagnostic view of ``xmlRendicontazione`` (no content is kept)."""

    compression: Optional[str]
    decode_detail: Optional[str]
    xml_root_namespace: Optional[str]
    xml_root_name: Optional[str]
    versione_oggetto: Optional[str]
    dates: Optional[Dict[str, Dict[str, Any]]]
    xsd_valid: Optional[bool]
    xsd_error: Optional[str]


def _signature(data: bytes) -> str:
    """Classify bytes as gzip, zip, xml (plain) or other."""
    if data.startswith(b"\x1f\x8b"):
        return "gzip"
    if data.startswith(b"PK\x03\x04"):
        return "zip"
    text = data[3:] if data.startswith(b"\xef\xbb\xbf") else data
    if text.lstrip(b" \t\r\n").startswith(b"<"):
        return "xml"
    return "other"


def _over_limit(limit: int) -> str:
    """Return the detail used when the decompressed size exceeds the limit."""
    return f"contenuto decompresso oltre il limite di {limit} byte"


def _gunzip_limited(data: bytes, limit: int) -> Tuple[Optional[bytes], Optional[str]]:
    """Decompress a gzip stream reading at most ``limit`` bytes."""
    decompressor = zlib.decompressobj(16 + zlib.MAX_WBITS)
    try:
        output = decompressor.decompress(data, limit + 1)
    except zlib.error:
        return None, "gzip non valido"
    if len(output) > limit:
        return None, _over_limit(limit)
    if not decompressor.eof:
        return None, "gzip troncato"
    return output, None


def _unzip_first_limited(data: bytes, limit: int) -> Tuple[Optional[bytes], Optional[str]]:
    """Read the first zip member, checking declared and actual size against ``limit``."""
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            members = archive.infolist()
            if not members:
                return None, "zip senza membri"
            first = members[0]
            if first.file_size > limit:
                return None, _over_limit(limit)
            with archive.open(first) as member:
                output = member.read(limit + 1)
    except (zipfile.BadZipFile, zipfile.LargeZipFile, RuntimeError, NotImplementedError,
            EOFError, zlib.error, OSError) as exc:
        return None, f"zip non leggibile ({type(exc).__name__})"
    if len(output) > limit:
        return None, _over_limit(limit)
    note = f"zip con {len(members)} membri: analizzato il primo" if len(members) > 1 else None
    return output, note


def _safe_parser() -> etree.XMLParser:
    """Return an lxml parser without entity resolution, DTD loading or network."""
    return etree.XMLParser(
        resolve_entities=False,
        no_network=True,
        load_dtd=False,
        dtd_validation=False,
        huge_tree=False,
    )


def _date_values(root: Any) -> Dict[str, Dict[str, Any]]:
    """Return distinct raw values (limited) and total count of each date element."""
    result: Dict[str, Dict[str, Any]] = {}
    for name in DATE_ELEMENTS:
        values = [element.text if element.text is not None else "" for element in root.iter(f"{{*}}{name}")]
        distinct: List[str] = []
        for value in values:
            if value not in distinct:
                distinct.append(value)
        result[name] = {"values": [_short(v, 64) for v in distinct[:MAX_DATE_VALUES]], "count": len(values)}
    return result


def _validate_against_xsd(root: Any) -> Tuple[Optional[bool], Optional[str]]:
    """Validate ``root`` against the versioned FlussoRiversamento XSD (loaded now)."""
    try:
        schema = etree.XMLSchema(etree.parse(str(XSD_PATH), _safe_parser()))
    except (OSError, etree.XMLSyntaxError, etree.XMLSchemaParseError) as exc:
        return None, f"XSD non caricabile ({type(exc).__name__})"
    if schema.validate(root):
        return True, None
    first = next(iter(schema.error_log), None)
    if first is None:
        return False, None
    return False, _short(f"riga {first.line}: {first.message}", MAX_XSD_ERROR)


def _diagnose_flow_content(raw_base64: Optional[str]) -> _FlowDiagnosis:
    """Decode and inspect ``xmlRendicontazione`` for the probe line only."""
    empty = _FlowDiagnosis(None, None, None, None, None, None, None, None)
    if raw_base64 is None:
        return empty
    try:
        decoded = base64.b64decode("".join(raw_base64.split()), validate=True)
    except (binascii.Error, ValueError):
        return empty._replace(compression="invalid-base64", decode_detail="base64 non valido")
    if decoded == b"":
        return empty._replace(compression="other", decode_detail="contenuto vuoto")
    compression = _signature(decoded)
    limit = MAX_DECOMPRESSED_BYTES
    details: List[str] = []
    if compression == "gzip":
        content, detail = _gunzip_limited(decoded, limit)
    elif compression == "zip":
        content, detail = _unzip_first_limited(decoded, limit)
    elif compression == "xml":
        content, detail = decoded, None
    else:
        return empty._replace(compression="other", decode_detail="contenuto non riconosciuto")
    if detail:
        details.append(detail)
    if content is None:
        return empty._replace(compression=compression, decode_detail="; ".join(details))
    if _signature(content) != "xml":
        details.append("contenuto decompresso non XML")
        return empty._replace(compression=compression, decode_detail="; ".join(details))
    try:
        root = etree.fromstring(content, _safe_parser())
    except etree.XMLSyntaxError:
        details.append("XML non ben formato")
        return empty._replace(compression=compression, decode_detail="; ".join(details))
    docinfo = root.getroottree().docinfo
    if docinfo.doctype or getattr(docinfo, "internalDTD", None) is not None:
        details.append("DOCTYPE non ammesso")
        return empty._replace(compression=compression, decode_detail="; ".join(details))
    qname = etree.QName(root)
    versione = root.find("{*}versioneOggetto")
    xsd_valid, xsd_error = _validate_against_xsd(root)
    return _FlowDiagnosis(
        compression=compression,
        decode_detail="; ".join(details) or None,
        xml_root_namespace=qname.namespace,
        xml_root_name=qname.localname,
        versione_oggetto=None if versione is None else _short(versione.text or "", 64),
        dates=_date_values(root),
        xsd_valid=xsd_valid,
        xsd_error=xsd_error,
    )


def _fill_flow(record: Dict[str, Any], response: FlowResponse) -> None:
    """Record base64 length and content diagnostics of a parsed flow response."""
    record["base64_length"] = response.xml_rendicontazione_length
    if response.parse_outcome is not ParseOutcome.OK:
        return
    diagnosis = _diagnose_flow_content(response.xml_rendicontazione)
    record.update(diagnosis._asdict())


# --------------------------------------------------------------------------
# Entry point
# --------------------------------------------------------------------------


def main(
    argv: Optional[Sequence[str]] = None,
    *,
    config_loader: Optional[ConfigLoader] = None,
    sender: Sender = send_raw_soap_request,
    now: Optional[datetime] = None,
    out: Optional[TextIO] = None,
    err: Optional[TextIO] = None,
) -> int:
    """Run the probe and return the exit code (0, 1 or 2; see module docstring).

    ``config_loader``, ``sender``, ``now`` (timezone-aware) and the output
    streams are injectable; defaults are the shared loader, the shared raw SOAP
    transport, the UTC clock and sys.stdout/sys.stderr, all read at call time.
    Raises ValueError for a naive ``now``.
    """
    out = sys.stdout if out is None else out
    err = sys.stderr if err is None else err
    secrets: List[str] = []

    try:
        args = _parse_args(sys.argv[1:] if argv is None else argv, out)
    except _ParserExit as exit_request:
        return exit_request.status
    except _UsageError as exc:
        _emit_error(err, "usage", str(exc), secrets)
        return EXIT_USAGE_OR_CONFIG

    if now is None:
        now = datetime.now(timezone.utc)
    if now.tzinfo is None or now.utcoffset() is None:
        raise ValueError("now must be a timezone-aware datetime")
    today = now.astimezone(timezone.utc).date()

    loader = _default_config_loader if config_loader is None else config_loader
    try:
        config = loader()
    except Exception as exc:  # CLI boundary: any loader failure is a config error (exit 2)
        key, detail = _loader_error(exc)
        _emit_error(err, "config", detail, secrets, key=key, exception=type(exc).__name__)
        return EXIT_USAGE_OR_CONFIG

    try:
        settings = _read_settings(config, args.url_candidate, args.content_type, secrets)
    except _ConfigError as exc:
        _emit_error(err, "config", exc.detail, secrets, key=exc.key)
        return EXIT_USAGE_OR_CONFIG

    exit_code = EXIT_OK
    record = _list_record(settings)
    try:
        listing = request_flow_list(
            settings.service_config, settings.credentials, settings.organization, settings.psp, sender=sender
        )
    except LegacySoapTransportError as exc:
        _fill_transport_error(record, exc)
        _emit(out, record, secrets)
        return EXIT_CALL_FAILURE
    _fill_response(record, listing)
    _fill_list(record, listing)
    _emit(out, record, secrets)
    if listing.parse_outcome is not ParseOutcome.OK:
        exit_code = EXIT_CALL_FAILURE
    if args.max_flows == 0 or not is_usable_response(listing):
        return exit_code

    for flow_id in _select_flow_ids(listing.entries, today, args.max_flows):
        record = _flow_record(settings, flow_id)
        try:
            response = request_flow(
                settings.service_config, settings.credentials, flow_id,
                settings.organization, settings.psp, sender=sender,
            )
        except LegacySoapTransportError as exc:
            _fill_transport_error(record, exc)
            _emit(out, record, secrets)
            return EXIT_CALL_FAILURE
        _fill_response(record, response)
        _fill_flow(record, response)
        _emit(out, record, secrets)
        if response.parse_outcome is not ParseOutcome.OK:
            exit_code = EXIT_CALL_FAILURE
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
