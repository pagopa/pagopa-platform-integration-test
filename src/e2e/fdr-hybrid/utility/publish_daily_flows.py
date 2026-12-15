"""Daily publication of the fdr-hybrid dataset flows on FDR3 (command line, activity F11).

Usage, from the repository root (plan §3.3)::

    python src\\e2e\\fdr-hybrid\\utility\\publish_daily_flows.py [--date AAAA-MM-GG] [--rows R01,R03] [--dry-run]

Arguments:

- ``--date``: day D of the flows, ``AAAA-MM-GG`` (ASCII digits, valid calendar
  date); default today in UTC. A future day is refused, and so is today before
  05:00:00Z (``fdrDate`` is D at 05:00:00Z), in dry-run too. Past days are
  allowed. ``FDRHYBRID_FLOW_DATE`` is NOT applied here: it is the test-side
  override of ``flow_rules.resolve_flow_date``, which this script never calls.
- ``--rows``: comma-separated subset of ``R01..R06`` (case-sensitive; items are
  stripped; an empty list, an empty item, an unknown or a duplicated row is a
  usage error). Rows are processed in dataset order. Default: all rows.
- ``--dry-run``: fully offline plan, see below.

Checks run in this order: arguments, date, rows, then dry-run or real run.

Dry-run: no configuration loader, no secret resolver/Key Vault, no client, no
call. Only the unresolved suite configuration is read (``read_unresolved_config``:
Dynaconf on ``<suite>/<TARGET_ENV|uat>.yaml`` without resolving ``$name``) and
only the non-secret ``global_configuration.psp``, ``organization``,
``broker_psp`` and ``channel`` are validated; ``channel_password`` and the
``psp`` section are neither read nor validated. One JSON line per row with the
``RowResult.to_record()`` keys (``action`` ``planned``, ``operations`` empty)
plus ``planned_operations`` (``fdr3_publisher.PLANNED_OPERATIONS``).

Real run, before any call and in this order:

1. ``DUMP_HTTP`` set to a non-empty value is refused (``RestClient`` would print
   the subscription key and the bodies on stdout);
2. ``load_configurations(<suite folder>)`` (``TARGET_ENV``, ``SECRETS_RESOLVER``;
   imported lazily because ``src.conf.configuration`` disables urllib3 warnings
   at import);
3. validation, naming the key and never the value: ``psp.url`` (http/https with
   host, no credentials, query or fragment), ``psp.key_value``, ``psp.key_name``,
   ``psp.location`` (``header`` or ``query``), ``psp.timeout`` (finite seconds
   > 0), optional ``psp.verify_ssl`` (bool), ``global_configuration.psp``,
   ``organization``, ``broker_psp``, ``channel``. A used value must be a
   non-empty string, not ``PLACEHOLDER`` and not an unresolved ``$name``;
   identifiers must have no surrounding spaces and ``psp``/``organization``
   must be plain path segments. Only exception (user decision 14/12/2026):
   ``global_configuration.channel_password`` is sent as is as
   ``sender.password``, ``PLACEHOLDER`` included; empty, non-string or ``$name``
   is refused;
4. every selected flow built with ``flow_rules.build_flow`` (a PSP that does not
   fit the flow id is a configuration error) and the ``PublisherIdentity``;
5. the REST client, built from a clean dict of the validated values only
   (``url``, ``timeout``, ``key_name``, ``key_value``, ``location`` and
   ``verify_ssl`` only when configured) with ``build_rest_client`` and
   ``build_api_key_auth_from_config`` of ``src.utility.rest`` (lazy import:
   ``rest_client`` injects truststore and imports allure at import time).

Then ``fdr3_publisher.publish_flow`` for each row, one JSON line per row
(``RowResult.to_record()``), flushed after each line. A failed row does not stop
the others. The client session is closed at the end when exposed
(``client.session.close()``); a close failure is reported on stderr and does not
change the exit code.

Output: JSON lines on stdout (rows) and stderr (errors
``{"error": "usage"|"config"|"cleanup", "key", "detail", "exception"}``), never
bodies, keys or passwords. Every emitted string is also masked defensively
(``***``) with the configured ``psp.key_value`` and ``channel_password``.

Exit codes: ``0`` (``EXIT_OK``) every row published or already published (or
dry-run plan built); ``1`` (``EXIT_ROW_FAILURE``) at least one row failed; ``2``
(``EXIT_USAGE_OR_CONFIG``) usage or configuration error, no call made.

Import side effect: the only one is the idempotent ``sys.path`` bootstrap below
(repository root and this utility folder, each added only if absent), the same
pattern as ``legacy_probe.py``, needed when the file is run as a script. No
logging configuration, no change of ``os.environ`` or of the working directory.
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
import json  # noqa: E402
import math  # noqa: E402
import os  # noqa: E402
import re  # noqa: E402
from dataclasses import dataclass, field  # noqa: E402
from datetime import date, datetime, time, timezone  # noqa: E402
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, TextIO, Tuple  # noqa: E402
from urllib.parse import urlsplit  # noqa: E402

from fdr3_publisher import (  # noqa: E402
    ACTION_FAILED,
    ACTION_PLANNED,
    PATH_SEGMENT_PATTERN,
    PLANNED_OPERATIONS,
    PUBLISHER_PREFIX,
    PerformAction,
    PublisherIdentity,
    RowResult,
    publish_flow,
)
from flow_rules import ROW_KEYS, FlowDefinition, build_flow  # noqa: E402

SUITE_DIR = _UTILITY_DIR.parent

EXIT_OK = 0
EXIT_ROW_FAILURE = 1
EXIT_USAGE_OR_CONFIG = 2

DUMP_HTTP_ENV = "DUMP_HTTP"
TARGET_ENV_VAR = "TARGET_ENV"
DEFAULT_TARGET_ENV = "uat"
EARLIEST_PUBLICATION_TIME_UTC = time(5, 0, 0)
MASK = "***"

_PLACEHOLDER = "PLACEHOLDER"
_UNRESOLVED_SECRET = re.compile(r"\$[A-Za-z0-9_-]+")
_SECRET_NAME_IN_ERROR = re.compile(r"Secret '([A-Za-z0-9_-]+)'")
_SAFE_TOKEN = re.compile(r"[^A-Za-z0-9_.-]")
_TARGET_ENV_NAME = re.compile(r"[A-Za-z0-9_-]+")
_DATE_TEXT = re.compile(r"([0-9]{4})-([0-9]{2})-([0-9]{2})")
_API_KEY_LOCATIONS = ("header", "query")
_IDENTIFIER_NAMES = ("psp", "organization", "broker_psp", "channel")
_PATH_IDENTIFIERS = ("psp", "organization")
_MISSING = object()

ConfigLoader = Callable[[], Any]
ClientFactory = Callable[[Mapping[str, Any]], Any]


# --------------------------------------------------------------------------
# Command line
# --------------------------------------------------------------------------


class _UsageError(Exception):
    """Command-line usage error (exit 2, no call); ``key`` names the argument."""

    def __init__(self, detail: str, key: Optional[str] = None) -> None:
        """Store the value-free detail and the optional argument name."""
        super().__init__(detail)
        self.detail = detail
        self.key = key


class _ParserExit(Exception):
    """argparse asked to exit (help); carries the exit status."""

    def __init__(self, status: int) -> None:
        """Store the requested exit status."""
        super().__init__(status)
        self.status = status


class _ArgumentParser(argparse.ArgumentParser):
    """ArgumentParser that never exits the process nor writes to sys.stderr."""

    def __init__(self, *args: Any, publisher_out: TextIO, **kwargs: Any) -> None:
        """Remember the stream used for help output."""
        super().__init__(*args, **kwargs)
        self._publisher_out = publisher_out

    def error(self, message: str) -> None:  # type: ignore[override]
        """Raise a usage error instead of printing and exiting."""
        raise _UsageError(message)

    def exit(self, status: int = 0, message: Optional[str] = None) -> None:  # type: ignore[override]
        """Raise instead of terminating the interpreter."""
        raise _ParserExit(status)

    def print_help(self, file: Optional[TextIO] = None) -> None:
        """Write help to the injected output stream."""
        super().print_help(file if file is not None else self._publisher_out)

    def print_usage(self, file: Optional[TextIO] = None) -> None:
        """Write usage to the injected output stream."""
        super().print_usage(file if file is not None else self._publisher_out)


def _parse_args(argv: Sequence[str], out: TextIO) -> argparse.Namespace:
    """Parse the command line; raises _UsageError or _ParserExit."""
    parser = _ArgumentParser(
        prog="publish_daily_flows.py",
        description="Publish the fdr-hybrid dataset flows of day D on FDR3 (idempotent, no retries).",
        allow_abbrev=False,
        publisher_out=out,
    )
    parser.add_argument("--date", default=None, metavar="AAAA-MM-GG", help="day D (default: today UTC)")
    parser.add_argument("--rows", default=None, metavar="R01,R03", help="subset of the dataset rows")
    parser.add_argument("--dry-run", action="store_true", help="print the plan only: no configuration secrets, no calls")
    return parser.parse_args(list(argv))


def _resolve_date(text: Optional[str], now_utc: datetime) -> date:
    """Return day D from ``--date`` (default today UTC) or raise _UsageError."""
    today = now_utc.date()
    if text is None:
        flow_date = today
    else:
        candidate = text.strip()
        match = _DATE_TEXT.fullmatch(candidate)
        if match is None:
            raise _UsageError("formato atteso AAAA-MM-GG", key="--date")
        try:
            flow_date = date(int(match.group(1)), int(match.group(2)), int(match.group(3)))
        except ValueError:
            raise _UsageError("data di calendario non valida", key="--date") from None
    if flow_date > today:
        raise _UsageError("data futura rispetto a oggi UTC: non ammessa", key="--date")
    if flow_date == today and now_utc.time() < EARLIEST_PUBLICATION_TIME_UTC:
        raise _UsageError("il giorno corrente si pubblica solo dalle 05:00:00Z", key="--date")
    return flow_date


def _resolve_rows(text: Optional[str]) -> Tuple[str, ...]:
    """Return the selected row keys in dataset order or raise _UsageError (no values echoed)."""
    if text is None:
        return ROW_KEYS
    if text.strip() == "":
        raise _UsageError("elenco di righe vuoto", key="--rows")
    items = [item.strip() for item in text.split(",")]
    if any(item == "" for item in items):
        raise _UsageError("elemento vuoto nell'elenco di righe", key="--rows")
    if any(item not in ROW_KEYS for item in items):
        raise _UsageError(f"riga sconosciuta: ammesse {', '.join(ROW_KEYS)}", key="--rows")
    if len(set(items)) != len(items):
        raise _UsageError("riga ripetuta nell'elenco", key="--rows")
    return tuple(key for key in ROW_KEYS if key in items)


# --------------------------------------------------------------------------
# Configuration
# --------------------------------------------------------------------------


class _ConfigError(Exception):
    """Invalid configuration value: carries the key path and a value-free detail."""

    def __init__(self, key: Optional[str], detail: str) -> None:
        """Store key path and detail."""
        super().__init__(f"{key}: {detail}")
        self.key = key
        self.detail = detail


@dataclass(frozen=True)
class _Identifiers:
    """Validated non-secret identifiers of ``global_configuration``."""

    psp: str
    organization: str
    broker_psp: str
    channel: str


@dataclass(frozen=True)
class _Settings:
    """Validated real-run inputs; secrets are hidden from repr."""

    identifiers: _Identifiers
    channel_password: str = field(repr=False)
    service: Mapping[str, Any] = field(repr=False)


def read_unresolved_config(suite_dir: Path = SUITE_DIR, environ: Optional[Mapping[str, str]] = None) -> Any:
    """Read ``<suite_dir>/<TARGET_ENV|uat (lower)>.yaml`` WITHOUT resolving ``$name`` secrets.

    Same file selection as ``load_configurations`` but no ``solve_configurations``
    and no secret resolver: no Key Vault or ``config/.secrets.yaml`` access.
    Dynaconf is imported lazily; it still applies its own ``DYNACONF_*``
    environment overrides, like the shared loader. Returns a plain dict
    (``to_dict()``, top-level keys upper-case). Raises ValueError for a
    ``TARGET_ENV`` that is not a simple name and FileNotFoundError when the file
    does not exist.
    """
    env = os.environ if environ is None else environ
    target = env.get(TARGET_ENV_VAR, DEFAULT_TARGET_ENV)
    if not isinstance(target, str) or not _TARGET_ENV_NAME.fullmatch(target):
        raise ValueError(f"{TARGET_ENV_VAR} must be a simple environment name such as uat")
    path = Path(suite_dir) / f"{target.lower()}.yaml"
    if not path.is_file():
        raise FileNotFoundError(f"Configuration file '{path.name}' not found in the suite folder.")
    from dynaconf import Dynaconf

    return Dynaconf(settings_files=[str(path)]).to_dict()


def _default_config_loader() -> Any:
    """Load ``<TARGET_ENV>.yaml`` of the suite with the shared loader (lazy import)."""
    from src.conf.configuration import load_configurations

    return load_configurations(str(SUITE_DIR))


def _default_client_factory(service: Mapping[str, Any]) -> Any:
    """Build the REST client with the shared factories (lazy import of src.utility.rest)."""
    from src.utility.rest import build_api_key_auth_from_config, build_rest_client

    return build_rest_client(service, build_api_key_auth_from_config(service))


def _as_mapping(node: Any) -> Optional[Mapping[str, Any]]:
    """Return ``node`` as a Mapping (``to_dict()`` supported) or None."""
    if node is None:
        return None
    to_dict = getattr(node, "to_dict", None)
    if callable(to_dict):
        node = to_dict()
    return node if isinstance(node, Mapping) else None


def _find(node: Any, key: str) -> Any:
    """Read ``key`` case-insensitively from a Mapping/Dynaconf node; ``_MISSING`` if absent."""
    mapping = _as_mapping(node)
    if mapping is None:
        return _MISSING
    if key in mapping:
        return mapping[key]
    for configured, value in mapping.items():
        if isinstance(configured, str) and configured.lower() == key.lower():
            return value
    return _MISSING


def _get(node: Any, key: str) -> Any:
    """Like ``_find`` but returns None for an absent key."""
    value = _find(node, key)
    return None if value is _MISSING else value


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


def _read_identifiers(global_conf: Mapping[str, Any]) -> _Identifiers:
    """Validate the four non-secret identifiers strictly (dry-run and real run)."""
    values: Dict[str, str] = {}
    for name in _IDENTIFIER_NAMES:
        key = f"global_configuration.{name}"
        value = _require_text(_get(global_conf, name), key)
        if value != value.strip():
            raise _ConfigError(key, "spazi iniziali o finali non ammessi")
        if name in _PATH_IDENTIFIERS and not PATH_SEGMENT_PATTERN.fullmatch(value):
            raise _ConfigError(
                key, "caratteri non ammessi nel percorso REST (ammessi lettere, cifre, punto, trattini, tilde)"
            )
        values[name] = value
    return _Identifiers(**values)


def _require_channel_password(value: Any) -> str:
    """Apply the channel_password exception: PLACEHOLDER allowed, empty or ``$name`` refused."""
    key = "global_configuration.channel_password"
    if value is None:
        raise _ConfigError(key, "valore assente")
    if not isinstance(value, str):
        raise _ConfigError(key, f"deve essere una stringa (trovato {type(value).__name__})")
    stripped = value.strip()
    if stripped == "":
        raise _ConfigError(key, "valore vuoto")
    if _UNRESOLVED_SECRET.fullmatch(stripped):
        raise _ConfigError(key, "segreto non risolto")
    return value


def _remember_secret(value: Any, secrets: List[str]) -> None:
    """Add a string secret to the masking list as soon as it is read.

    Blank values are skipped: they are refused by the validation anyway and
    masking whitespace would only garble the output.
    """
    if isinstance(value, str) and value.strip() != "" and value not in secrets:
        secrets.append(value)


def _read_settings(config: Any, secrets: List[str]) -> _Settings:
    """Validate every configuration value used by the real run; collects secrets first."""
    psp_node = _as_mapping(_get(config, "psp"))
    global_node = _as_mapping(_get(config, "global_configuration"))
    _remember_secret(_get(psp_node, "key_value"), secrets)
    _remember_secret(_get(global_node, "channel_password"), secrets)

    psp = _require_section(config, "psp", "psp")
    url = _require_text(_get(psp, "url"), "psp.url")
    _check_url(url, "psp.url")
    key_value = _require_text(_get(psp, "key_value"), "psp.key_value")
    key_name = _require_text(_get(psp, "key_name"), "psp.key_name")
    location = _get(psp, "location")
    if location is None:
        raise _ConfigError("psp.location", "valore assente")
    if not isinstance(location, str) or location not in _API_KEY_LOCATIONS:
        raise _ConfigError("psp.location", "deve essere header oppure query")
    timeout = _get(psp, "timeout")
    if (
        isinstance(timeout, bool)
        or not isinstance(timeout, (int, float))
        or not math.isfinite(timeout)
        or timeout <= 0
    ):
        raise _ConfigError("psp.timeout", "deve essere un numero di secondi maggiore di 0")
    verify_ssl = _find(psp, "verify_ssl")
    if verify_ssl is not _MISSING and not isinstance(verify_ssl, bool):
        raise _ConfigError("psp.verify_ssl", "se presente deve essere un booleano")

    global_conf = _require_section(config, "global_configuration", "global_configuration")
    identifiers = _read_identifiers(global_conf)
    channel_password = _require_channel_password(_get(global_conf, "channel_password"))

    service: Dict[str, Any] = {
        "url": url.strip(),
        "timeout": timeout,
        "key_name": key_name,
        "key_value": key_value,
        "location": location,
    }
    if verify_ssl is not _MISSING:
        service["verify_ssl"] = verify_ssl
    return _Settings(identifiers=identifiers, channel_password=channel_password, service=service)


def _build_flows(row_keys: Sequence[str], flow_date: date, psp: str) -> List[FlowDefinition]:
    """Build the selected flows; a PSP unusable in the flow id is a configuration error."""
    flows: List[FlowDefinition] = []
    for key in row_keys:
        try:
            flows.append(build_flow(key, flow_date, psp))
        except ValueError:
            raise _ConfigError(
                "global_configuration.psp",
                "codice PSP non utilizzabile nell'identificativo del flusso (massimo 35 caratteri, [a-zA-Z0-9-_])",
            ) from None
    return flows


def _loader_error(exc: BaseException, env: Mapping[str, str]) -> Tuple[Optional[str], str]:
    """Return (key, detail) for a loader/reader failure without echoing its message."""
    if isinstance(exc, FileNotFoundError):
        target = _SAFE_TOKEN.sub("", str(env.get(TARGET_ENV_VAR, DEFAULT_TARGET_ENV)).lower())[:20]
        return None, f"file di configurazione della suite non trovato ({target}.yaml)"
    match = _SECRET_NAME_IN_ERROR.search(str(exc))
    if match:
        return match.group(1), "segreto non risolto"
    return None, "caricamento della configurazione fallito"


# --------------------------------------------------------------------------
# Output
# --------------------------------------------------------------------------


def _mask(value: Any, secrets: Sequence[str]) -> Any:
    """Return a copy of a JSON-ready value with every secret replaced by ``***`` in strings.

    Masking works on the structure (keys and string values), so the emitted line
    stays valid JSON whatever the secret looks like.
    """
    if isinstance(value, str):
        for secret in sorted({item for item in secrets if item}, key=len, reverse=True):
            value = value.replace(secret, MASK)
        return value
    if isinstance(value, Mapping):
        return {_mask(key, secrets): _mask(item, secrets) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_mask(item, secrets) for item in value]
    return value


def _emit(stream: TextIO, record: Mapping[str, Any], secrets: Sequence[str]) -> None:
    """Write one masked JSON line and flush it."""
    stream.write(json.dumps(_mask(record, secrets), ensure_ascii=True) + "\n")
    stream.flush()


def _emit_error(
    stream: TextIO,
    kind: str,
    detail: str,
    secrets: Sequence[str],
    key: Optional[str] = None,
    exception: Optional[str] = None,
) -> None:
    """Write one JSON error line (no values, no secrets)."""
    _emit(stream, {"error": kind, "key": key, "detail": detail, "exception": exception}, secrets)


# --------------------------------------------------------------------------
# Runs
# --------------------------------------------------------------------------


def _dry_run(
    flow_date: date,
    row_keys: Sequence[str],
    raw_config_reader: Optional[ConfigLoader],
    env: Mapping[str, str],
    out: TextIO,
    err: TextIO,
    secrets: List[str],
) -> int:
    """Print the plan from the unresolved configuration only (no loader, client or call)."""
    try:
        # SUITE_DIR is read at call time on purpose (tests may point it to a temporary folder).
        raw = read_unresolved_config(SUITE_DIR, env) if raw_config_reader is None else raw_config_reader()
    except Exception as exc:  # CLI boundary: any reader failure is a config error (exit 2)
        key, detail = _loader_error(exc, env)
        _emit_error(err, "config", detail, secrets, key=key, exception=type(exc).__name__)
        return EXIT_USAGE_OR_CONFIG
    try:
        global_conf = _require_section(raw, "global_configuration", "global_configuration")
        identifiers = _read_identifiers(global_conf)
        flows = _build_flows(row_keys, flow_date, identifiers.psp)
    except _ConfigError as exc:
        _emit_error(err, "config", exc.detail, secrets, key=exc.key)
        return EXIT_USAGE_OR_CONFIG
    for flow in flows:
        record = RowResult.for_flow(
            flow,
            ACTION_PLANNED,
            message=f"{PUBLISHER_PREFIX} dry-run: nessuna chiamata eseguita | flusso={flow.fdr} riga={flow.key}",
        ).to_record()
        record["planned_operations"] = list(PLANNED_OPERATIONS)
        _emit(out, record, secrets)
    return EXIT_OK


def _publish_row(
    client: Any, flow: FlowDefinition, identity: PublisherIdentity, perform_action: Optional[PerformAction]
) -> RowResult:
    """Publish one row; an exception escaping the publisher fails only that row."""
    try:
        return publish_flow(client, flow, identity, perform_action=perform_action)
    except Exception as exc:  # CLI boundary: the row fails with the type name only, the run goes on
        return RowResult.for_flow(
            flow,
            ACTION_FAILED,
            message=(
                f"{PUBLISHER_PREFIX} errore della publisher | flusso={flow.fdr} riga={flow.key} "
                f"| eccezione={type(exc).__name__}"
            ),
        )


def _close_client(client: Any, err: TextIO, secrets: Sequence[str]) -> None:
    """Close ``client.session`` when exposed; a failure is reported on stderr."""
    close = getattr(getattr(client, "session", None), "close", None)
    if not callable(close):
        return
    try:
        close()
    except Exception as exc:  # cleanup boundary: reported, the row outcomes and exit code are kept
        _emit_error(
            err, "cleanup", "chiusura della sessione HTTP del client fallita", secrets, exception=type(exc).__name__
        )


def _real_run(
    flow_date: date,
    row_keys: Sequence[str],
    config_loader: Optional[ConfigLoader],
    client_factory: Optional[ClientFactory],
    perform_action: Optional[PerformAction],
    env: Mapping[str, str],
    out: TextIO,
    err: TextIO,
    secrets: List[str],
) -> int:
    """Validate everything, build the client, then publish each row (see module docstring)."""
    if env.get(DUMP_HTTP_ENV):
        _emit_error(
            err, "config", "DUMP_HTTP impostata: il client REST stamperebbe chiave e corpi; rimuoverla",
            secrets, key=DUMP_HTTP_ENV,
        )
        return EXIT_USAGE_OR_CONFIG

    loader = _default_config_loader if config_loader is None else config_loader
    try:
        config = loader()
    except Exception as exc:  # CLI boundary: any loader failure is a config error (exit 2)
        key, detail = _loader_error(exc, env)
        _emit_error(err, "config", detail, secrets, key=key, exception=type(exc).__name__)
        return EXIT_USAGE_OR_CONFIG

    try:
        settings = _read_settings(config, secrets)
        flows = _build_flows(row_keys, flow_date, settings.identifiers.psp)
        try:
            identity = PublisherIdentity(
                psp=settings.identifiers.psp,
                organization=settings.identifiers.organization,
                broker_psp=settings.identifiers.broker_psp,
                channel=settings.identifiers.channel,
                channel_password=settings.channel_password,
            )
        except ValueError:
            raise _ConfigError("global_configuration", "identita' del mittente non valida") from None
    except _ConfigError as exc:
        _emit_error(err, "config", exc.detail, secrets, key=exc.key)
        return EXIT_USAGE_OR_CONFIG

    factory = _default_client_factory if client_factory is None else client_factory
    try:
        client = factory(dict(settings.service))
    except Exception as exc:  # CLI boundary: client construction failure is a config error (exit 2)
        _emit_error(
            err, "config", "costruzione del client REST fallita", secrets, key="psp", exception=type(exc).__name__
        )
        return EXIT_USAGE_OR_CONFIG

    exit_code = EXIT_OK
    try:
        for flow in flows:
            result = _publish_row(client, flow, identity, perform_action)
            _emit(out, result.to_record(), secrets)
            if result.action == ACTION_FAILED:
                exit_code = EXIT_ROW_FAILURE
    finally:
        _close_client(client, err, secrets)
    return exit_code


# --------------------------------------------------------------------------
# Entry point
# --------------------------------------------------------------------------


def main(
    argv: Optional[Sequence[str]] = None,
    *,
    config_loader: Optional[ConfigLoader] = None,
    raw_config_reader: Optional[ConfigLoader] = None,
    client_factory: Optional[ClientFactory] = None,
    perform_action: Optional[PerformAction] = None,
    environ: Optional[Mapping[str, str]] = None,
    now: Optional[datetime] = None,
    out: Optional[TextIO] = None,
    err: Optional[TextIO] = None,
) -> int:
    """Run the publisher and return the exit code (0, 1 or 2; see module docstring).

    Every dependency is injectable; defaults are read at call time: the shared
    ``load_configurations`` of the suite folder, ``read_unresolved_config`` (dry-run),
    ``build_rest_client``/``build_api_key_auth_from_config``, the real
    ``perform_fdr_action``, ``os.environ``, the UTC clock and
    sys.stdout/sys.stderr. ``environ`` drives ``DUMP_HTTP`` and the
    ``TARGET_ENV`` of the dry-run reader and of error messages (the shared
    loader reads the process environment). Raises ValueError for a naive ``now``.
    """
    out = sys.stdout if out is None else out
    err = sys.stderr if err is None else err
    env: Mapping[str, str] = os.environ if environ is None else environ
    secrets: List[str] = []

    try:
        args = _parse_args(sys.argv[1:] if argv is None else argv, out)
    except _ParserExit as exit_request:
        return exit_request.status
    except _UsageError as exc:
        _emit_error(err, "usage", exc.detail, secrets, key=exc.key)
        return EXIT_USAGE_OR_CONFIG

    if now is None:
        now = datetime.now(timezone.utc)
    if now.tzinfo is None or now.utcoffset() is None:
        raise ValueError("now must be a timezone-aware datetime")
    now_utc = now.astimezone(timezone.utc)

    try:
        flow_date = _resolve_date(args.date, now_utc)
        row_keys = _resolve_rows(args.rows)
    except _UsageError as exc:
        _emit_error(err, "usage", exc.detail, secrets, key=exc.key)
        return EXIT_USAGE_OR_CONFIG

    if args.dry_run:
        return _dry_run(flow_date, row_keys, raw_config_reader, env, out, err, secrets)
    return _real_run(
        flow_date, row_keys, config_loader, client_factory, perform_action, env, out, err, secrets
    )


if __name__ == "__main__":
    sys.exit(main())
