"""SOAP envelopes and response reading for the FDR1 legacy EC reads (nodeForPa).

Scope: the two read-only operations an EC uses to retrieve FDR1 flows,
``nodoChiediElencoFlussiRendicontazione`` and ``nodoChiediFlussoRendicontazione``.

Contract (plan §2.1): SOAP 1.1, document/literal, SOAPAction equal to the
operation name. The body root element is in ``http://ws.pagamenti.telematici.gov/``
with an explicit prefix (``ws:``); its children are NOT qualified, so no default
namespace is ever declared. Request children follow the XSD order.

Imports: this module is loaded as a top-level module (``import legacy_soap``),
so both the suite ``utility`` folder (for ``flow_rules``) and the repository
root (for ``src.utility``) must be on ``sys.path``; the unit-test conftest and
``legacy_probe.py`` take care of that. Importing has no side effects: no
configuration, network, clock or logging access.

Transport reuses ``src.utility.soap.soap_raw_client.send_raw_soap_request``
(injectable as ``sender`` with the positional signature
``sender(service_config, soap_action, body)``); no WSDL-based zeep client.

Parse outcomes (``ParseOutcome``):

- ``ok``: the expected ``<operation>Risposta`` element was found and its content
  is consistent with the XSD (fault/list/flow fields read).
- ``not-xml``: the transport returned no XML root (empty body or non-XML body:
  the shared utility does not distinguish them).
- ``soap-fault``: the SOAP Body has a SOAP 1.1 ``Fault`` and no ``...Risposta``.
- ``missing-response-element``: XML received but no Envelope/Body/``...Risposta``.
- ``invalid-content``: ``...Risposta`` present but its content is not usable
  (e.g. duplicated elements, ``totRestituiti`` not an ``xsd:int``, a list entry
  without ``identificativoFlusso``/``dataOraFlusso``). When the outcome is not
  ``ok`` the payload fields (``tot_restituiti``, ``entries``,
  ``xml_rendicontazione``) are empty and must not be used.

A fault (application ``ctRisposta`` fault or envelope SOAP Fault) is data in
the result, never an exception. The guard helpers (``require_usable_response``
and the ``*_or_guard`` wrappers) turn unusable responses into ``GuardViolation``
(``[TEST NON VALIDO]``, plan §3.5) with a one-line message (plan §3.8).

Known limits of the shared transport (not changed here):

- the raw response text is not returned: an empty body and a non-XML body are
  indistinguishable (``not-xml``) and the size is only known from the
  ``Content-Length`` header, when present;
- namespaces/prefixes and ``xsi:*`` attributes are stripped before parsing, so
  the namespace of the response root cannot be verified and ``xsi:nil`` entries
  are seen as empty elements (reported as ``invalid-content``).

Exception chaining: ``LegacySoapTransportError`` is raised ``from`` the original
``SoapClientError`` to keep the technical cause for debugging. The original
message contains the configured URL and the library error text (no password:
the password travels only in the body; the gateway key travels in a header and
is not part of request-library error messages). Our own message contains only
operation, host+path and exception type names. Callers that print exceptions
must not configure secrets inside URLs (``legacy_probe.py`` rejects URLs with
user info or query string).

Dates are kept raw (``dataOraFlusso`` exactly as received): no timezone
conversion happens here (plan §5).
"""

from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Callable, Iterable, List, Mapping, NamedTuple, Optional, Tuple
from urllib.parse import urlsplit

from flow_rules import GuardViolation
from src.utility.soap.soap_client import SoapClientError
from src.utility.soap.soap_raw_client import send_raw_soap_request

SOAP_ENVELOPE_NAMESPACE = "http://schemas.xmlsoap.org/soap/envelope/"
NODE_FOR_PA_NAMESPACE = "http://ws.pagamenti.telematici.gov/"
BODY_PREFIX = "ws"
LIST_OPERATION = "nodoChiediElencoFlussiRendicontazione"
FLOW_OPERATION = "nodoChiediFlussoRendicontazione"
RESPONSE_SUFFIX = "Risposta"
GATEWAY_KEY_HEADER = "Ocp-Apim-Subscription-Key"

TEXT35_MIN_LENGTH = 1
TEXT35_MAX_LENGTH = 35
PASSWORD_MIN_LENGTH = 8
PASSWORD_MAX_LENGTH = 15

MASK = "***"

_XSD_INT_MIN = -(2 ** 31)
_XSD_INT_MAX = 2 ** 31 - 1
_XSD_INT = re.compile(r"[+-]?[0-9]+")
_DIGITS = re.compile(r"[0-9]+")
# XML 1.0 Char production: tab, LF, CR, 0x20-0xD7FF, 0xE000-0xFFFD, 0x10000-0x10FFFF.
# Built with chr() so that the source stays ASCII-only.
_XML_ALLOWED = "\t\n\r" + "".join(
    f"{chr(low)}-{chr(high)}" for low, high in ((0x20, 0xD7FF), (0xE000, 0xFFFD), (0x10000, 0x10FFFF))
)
_XML_INVALID_CHARS = re.compile(f"[^{_XML_ALLOWED}]")
_SAFE_NAME = re.compile(r"[^\w.\-]")
_DETAIL_LIMIT = 200

Sender = Callable[[Any, str, str], Tuple[int, Optional[ET.Element], Mapping[str, Any]]]


class ParseOutcome(str, Enum):
    """Outcome of reading a legacy SOAP response (see the module docstring)."""

    OK = "ok"
    NOT_XML = "not-xml"
    SOAP_FAULT = "soap-fault"
    MISSING_RESPONSE_ELEMENT = "missing-response-element"
    INVALID_CONTENT = "invalid-content"


class LegacySoapTransportError(SoapClientError):
    """Transport failure of a legacy SOAP read, with a secret-free message.

    Carries the operation, the endpoint as host+path, the type name of the
    original ``SoapClientError`` and the type name of its underlying cause.
    """

    def __init__(self, operation: str, endpoint: str, original: BaseException) -> None:
        """Build the message from safe parts only (never the original text)."""
        self.operation = operation
        self.endpoint = endpoint
        self.original_type = type(original).__name__
        cause = original.__cause__ if original.__cause__ is not None else original.__context__
        self.cause_type: Optional[str] = type(cause).__name__ if cause is not None else None
        message = (
            f"errore di trasporto SOAP | operazione={operation} endpoint={endpoint} "
            f"| eccezione={self.original_type}"
        )
        if self.cause_type is not None:
            message += f" causa={self.cause_type}"
        super().__init__(message)


@dataclass(frozen=True)
class EcCredentials:
    """EC credentials for nodeForPa reads; the password never appears in repr/str."""

    intermediary: str
    station: str
    password: str = field(repr=False)


@dataclass(frozen=True)
class ApplicationFault:
    """``ctRisposta`` fault (``ctFaultBean``): every present field as raw text."""

    fault_code: Optional[str]
    fault_string: Optional[str]
    fault_id: Optional[str]
    description: Optional[str]
    serial: Optional[str]
    original_fault_code: Optional[str]
    original_fault_string: Optional[str]
    original_description: Optional[str]


@dataclass(frozen=True)
class SoapEnvelopeFault:
    """SOAP 1.1 ``Fault`` found in the envelope Body (raw text)."""

    faultcode: Optional[str]
    faultstring: Optional[str]


@dataclass(frozen=True)
class FlowListEntry:
    """One ``idRendicontazione`` entry; ``flow_datetime_raw`` is not converted."""

    flow_id: str
    flow_datetime_raw: str


@dataclass(frozen=True)
class LegacyResponse:
    """Fields common to both legacy read results (no config, headers or secrets)."""

    operation: str
    endpoint: str
    http_status: int
    content_length: Optional[int]
    parse_outcome: ParseOutcome
    parse_detail: Optional[str]
    fault: Optional[ApplicationFault]
    soap_fault: Optional[SoapEnvelopeFault]


@dataclass(frozen=True)
class FlowListResponse(LegacyResponse):
    """Result of ``nodoChiediElencoFlussiRendicontazione``.

    ``list_present`` distinguishes an absent ``elencoFlussiRendicontazione``
    (False) from an empty one (True, ``tot_restituiti`` 0, no entries).
    """

    list_present: bool
    tot_restituiti: Optional[int]
    entries: Tuple[FlowListEntry, ...]


@dataclass(frozen=True)
class FlowResponse(LegacyResponse):
    """Result of ``nodoChiediFlussoRendicontazione``.

    ``xml_rendicontazione`` is the raw base64 text (not decoded, hidden from
    repr); ``xml_rendicontazione_length`` is its length in characters.
    """

    flow_id: str
    xml_rendicontazione: Optional[str] = field(repr=False)
    xml_rendicontazione_length: Optional[int] = field(init=False)

    def __post_init__(self) -> None:
        """Derive the base64 text length (None when the element is absent)."""
        length = None if self.xml_rendicontazione is None else len(self.xml_rendicontazione)
        object.__setattr__(self, "xml_rendicontazione_length", length)


# --------------------------------------------------------------------------
# Validation and envelopes
# --------------------------------------------------------------------------


def _check_xml_chars(field_name: str, value: str) -> None:
    """Reject characters that cannot be represented in XML 1.0 (ValueError)."""
    if _XML_INVALID_CHARS.search(value):
        raise ValueError(f"{field_name} contains characters not allowed in XML 1.0")


def validate_text35(field_name: str, value: object) -> str:
    """Return ``value`` if it is a string of 1..35 characters (``stText35``).

    Raises ValueError naming the field, the constraint and the length found.
    """
    if not isinstance(value, str):
        raise ValueError(f"{field_name} must be a string (found {type(value).__name__})")
    if not TEXT35_MIN_LENGTH <= len(value) <= TEXT35_MAX_LENGTH:
        raise ValueError(
            f"{field_name} must be {TEXT35_MIN_LENGTH}..{TEXT35_MAX_LENGTH} characters "
            f"(stText35); found length {len(value)}"
        )
    _check_xml_chars(field_name, value)
    return value


def validate_password(value: object, field_name: str = "password") -> str:
    """Return ``value`` if it is a string of 8..15 characters (``stPassword``).

    The error message never contains the value nor its length.
    """
    if not isinstance(value, str):
        raise ValueError(f"{field_name} must be a string (found {type(value).__name__})")
    if not PASSWORD_MIN_LENGTH <= len(value) <= PASSWORD_MAX_LENGTH:
        raise ValueError(
            f"{field_name} must be {PASSWORD_MIN_LENGTH}..{PASSWORD_MAX_LENGTH} characters "
            "(stPassword); value and length not shown"
        )
    if _XML_INVALID_CHARS.search(value):
        raise ValueError(f"{field_name} contains characters not allowed in XML 1.0; value not shown")
    return value


def validate_flow_id(value: object, field_name: str = "identificativoFlusso") -> str:
    """Return ``value`` if it is a non-empty ``xsd:string`` representable in XML."""
    if not isinstance(value, str):
        raise ValueError(f"{field_name} must be a string (found {type(value).__name__})")
    if value == "":
        raise ValueError(f"{field_name} must be a non-empty string")
    _check_xml_chars(field_name, value)
    return value


def validate_credentials(credentials: object) -> EcCredentials:
    """Validate an ``EcCredentials`` instance against the XSD simple types."""
    if not isinstance(credentials, EcCredentials):
        raise ValueError(f"credentials must be EcCredentials (found {type(credentials).__name__})")
    validate_text35("identificativoIntermediarioPA", credentials.intermediary)
    validate_text35("identificativoStazioneIntermediarioPA", credentials.station)
    validate_password(credentials.password)
    return credentials


def _optional_text35(field_name: str, value: object) -> Optional[str]:
    """Validate an optional ``stText35``: None means omitted, "" is invalid."""
    if value is None:
        return None
    return validate_text35(field_name, value)


def _escape(value: str) -> str:
    """Escape a text value for XML element content (quotes and CR included)."""
    return (
        value.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
        .replace("\r", "&#13;")
    )


def _build_envelope(operation: str, fields: Iterable[Tuple[str, Optional[str]]]) -> str:
    """Build the SOAP 1.1 envelope: prefixed body root, unqualified children."""
    children = "".join(
        f"<{name}>{_escape(value)}</{name}>" for name, value in fields if value is not None
    )
    return (
        f'<soapenv:Envelope xmlns:soapenv="{SOAP_ENVELOPE_NAMESPACE}" '
        f'xmlns:{BODY_PREFIX}="{NODE_FOR_PA_NAMESPACE}">'
        "<soapenv:Header/>"
        "<soapenv:Body>"
        f"<{BODY_PREFIX}:{operation}>{children}</{BODY_PREFIX}:{operation}>"
        "</soapenv:Body>"
        "</soapenv:Envelope>"
    )


def _common_fields(
    credentials: object, organization: object, psp: object
) -> List[Tuple[str, Optional[str]]]:
    """Validate and return the five shared request fields in XSD order."""
    creds = validate_credentials(credentials)
    return [
        ("identificativoIntermediarioPA", creds.intermediary),
        ("identificativoStazioneIntermediarioPA", creds.station),
        ("password", creds.password),
        ("identificativoDominio", _optional_text35("identificativoDominio", organization)),
        ("identificativoPSP", _optional_text35("identificativoPSP", psp)),
    ]


def build_list_envelope(
    credentials: EcCredentials,
    organization: Optional[str] = None,
    psp: Optional[str] = None,
) -> str:
    """Return the ``nodoChiediElencoFlussiRendicontazione`` envelope.

    Optional fields are omitted when None. Raises ValueError on invalid input.
    """
    return _build_envelope(LIST_OPERATION, _common_fields(credentials, organization, psp))


def build_flow_envelope(
    credentials: EcCredentials,
    flow_id: str,
    organization: Optional[str] = None,
    psp: Optional[str] = None,
) -> str:
    """Return the ``nodoChiediFlussoRendicontazione`` envelope (flow id last).

    Optional fields are omitted when None. Raises ValueError on invalid input.
    """
    fields = _common_fields(credentials, organization, psp)
    fields.append(("identificativoFlusso", validate_flow_id(flow_id)))
    return _build_envelope(FLOW_OPERATION, fields)


# --------------------------------------------------------------------------
# Response reading
# --------------------------------------------------------------------------


def describe_endpoint(url: object) -> str:
    """Return ``host + path`` of ``url`` (no scheme, user info, port, query, fragment)."""
    if not isinstance(url, str) or url.strip() == "":
        return "(url non configurato)"
    try:
        parts = urlsplit(url.strip())
        host = parts.hostname
    except ValueError:
        return "(url non valido)"
    if not host:
        return "(url non valido)"
    return f"{host}{parts.path}"


def _config_url(service_config: Any) -> Any:
    """Read ``url`` from a mapping or attribute-style service configuration."""
    if isinstance(service_config, Mapping):
        return service_config.get("url")
    return getattr(service_config, "url", None)


def _content_length(headers: Any) -> Optional[int]:
    """Return the ``Content-Length`` header as int (case-insensitive) or None."""
    if not isinstance(headers, Mapping):
        return None
    for name, value in headers.items():
        if isinstance(name, str) and name.lower() == "content-length":
            text = str(value).strip()
            return int(text) if _DIGITS.fullmatch(text) else None
    return None


def _local_name(tag: Any) -> str:
    """Return the local name of an ElementTree tag (Clark notation tolerated)."""
    if not isinstance(tag, str):
        return ""
    return tag.rsplit("}", 1)[-1]


def _children(parent: ET.Element, name: str) -> List[ET.Element]:
    """Return the direct children of ``parent`` whose local name is ``name``."""
    return [child for child in list(parent) if _local_name(child.tag) == name]


def _raw_text(element: ET.Element) -> str:
    """Return the element text exactly as parsed ("" for an empty element)."""
    return element.text if element.text is not None else ""


def _first_text(parent: ET.Element, name: str) -> Optional[str]:
    """Return the raw text of the first child named ``name`` or None."""
    found = _children(parent, name)
    return _raw_text(found[0]) if found else None


def _safe_name(name: str) -> str:
    """Reduce a server-provided tag name to a short, safe token for details."""
    return _SAFE_NAME.sub("", name)[:64] or "?"


def _parse_xsd_int(text: str) -> Optional[int]:
    """Parse an ``xsd:int`` lexical value strictly; None if not valid."""
    candidate = text.strip(" \t\r\n")
    if not _XSD_INT.fullmatch(candidate):
        return None
    value = int(candidate)
    if not _XSD_INT_MIN <= value <= _XSD_INT_MAX:
        return None
    return value


class _Envelope(NamedTuple):
    """Envelope-level reading: outcome, detail, SOAP fault and response element."""

    outcome: ParseOutcome
    detail: Optional[str]
    soap_fault: Optional[SoapEnvelopeFault]
    response: Optional[ET.Element]


def _read_envelope(operation: str, root: Optional[ET.Element]) -> _Envelope:
    """Locate the ``<operation>Risposta`` element and any SOAP 1.1 Fault."""
    if root is None:
        return _Envelope(ParseOutcome.NOT_XML, "corpo vuoto o non XML", None, None)
    root_name = _local_name(root.tag)
    if root_name != "Envelope":
        return _Envelope(
            ParseOutcome.MISSING_RESPONSE_ELEMENT,
            f"radice {_safe_name(root_name)} invece di Envelope",
            None,
            None,
        )
    bodies = _children(root, "Body")
    if len(bodies) != 1:
        detail = "Body assente" if not bodies else "Body duplicato"
        return _Envelope(ParseOutcome.MISSING_RESPONSE_ELEMENT, detail, None, None)
    body = bodies[0]
    faults = _children(body, "Fault")
    soap_fault = None
    if faults:
        soap_fault = SoapEnvelopeFault(
            faultcode=_first_text(faults[0], "faultcode"),
            faultstring=_first_text(faults[0], "faultstring"),
        )
    expected = operation + RESPONSE_SUFFIX
    responses = _children(body, expected)
    if not responses:
        if soap_fault is not None:
            return _Envelope(ParseOutcome.SOAP_FAULT, f"SOAP Fault senza {expected}", soap_fault, None)
        found = [_local_name(child.tag) for child in list(body)]
        detail = f"Body senza {expected}; " + (
            f"trovato {_safe_name(found[0])}" if found else "Body vuoto"
        )
        return _Envelope(ParseOutcome.MISSING_RESPONSE_ELEMENT, detail, None, None)
    if len(responses) > 1:
        return _Envelope(ParseOutcome.INVALID_CONTENT, f"{expected} duplicato", soap_fault, None)
    return _Envelope(ParseOutcome.OK, None, soap_fault, responses[0])


def _read_application_fault(response: ET.Element) -> Tuple[Optional[ApplicationFault], Optional[str]]:
    """Read the optional ``fault``; return (fault, error detail when duplicated)."""
    faults = _children(response, "fault")
    if not faults:
        return None, None
    if len(faults) > 1:
        return None, "fault duplicato"
    node = faults[0]
    return (
        ApplicationFault(
            fault_code=_first_text(node, "faultCode"),
            fault_string=_first_text(node, "faultString"),
            fault_id=_first_text(node, "id"),
            description=_first_text(node, "description"),
            serial=_first_text(node, "serial"),
            original_fault_code=_first_text(node, "originalFaultCode"),
            original_fault_string=_first_text(node, "originalFaultString"),
            original_description=_first_text(node, "originalDescription"),
        ),
        None,
    )


def _read_flow_list(
    response: ET.Element,
) -> Tuple[bool, Optional[int], Tuple[FlowListEntry, ...], Optional[str]]:
    """Read ``elencoFlussiRendicontazione``: (present, total, entries, error detail)."""
    lists = _children(response, "elencoFlussiRendicontazione")
    if not lists:
        return False, None, (), None
    if len(lists) > 1:
        return True, None, (), "elencoFlussiRendicontazione duplicato"
    node = lists[0]
    totals = _children(node, "totRestituiti")
    if len(totals) != 1:
        detail = "totRestituiti assente" if not totals else "totRestituiti duplicato"
        return True, None, (), detail
    total = _parse_xsd_int(_raw_text(totals[0]))
    if total is None:
        return True, None, (), "totRestituiti non intero (xsd:int)"
    entries: List[FlowListEntry] = []
    for position, item in enumerate(_children(node, "idRendicontazione"), start=1):
        ids = _children(item, "identificativoFlusso")
        stamps = _children(item, "dataOraFlusso")
        if len(ids) != 1:
            return True, None, (), f"idRendicontazione[{position}]: identificativoFlusso assente o duplicato"
        if len(stamps) != 1:
            return True, None, (), f"idRendicontazione[{position}]: dataOraFlusso assente o duplicato"
        entries.append(FlowListEntry(flow_id=_raw_text(ids[0]), flow_datetime_raw=_raw_text(stamps[0])))
    return True, total, tuple(entries), None


def _read_flow_content(response: ET.Element) -> Tuple[Optional[str], Optional[str]]:
    """Read the optional raw base64 ``xmlRendicontazione``: (text, error detail)."""
    nodes = _children(response, "xmlRendicontazione")
    if not nodes:
        return None, None
    if len(nodes) > 1:
        return None, "xmlRendicontazione duplicato"
    return _raw_text(nodes[0]), None


def parse_flow_list_response(
    endpoint: str,
    http_status: int,
    root: Optional[ET.Element],
    headers: Any = None,
) -> FlowListResponse:
    """Build a ``FlowListResponse`` from a namespace-stripped (or Clark) XML root."""
    envelope = _read_envelope(LIST_OPERATION, root)
    outcome, detail = envelope.outcome, envelope.detail
    fault = None
    list_present, total, entries = False, None, ()
    if envelope.response is not None:
        fault, fault_error = _read_application_fault(envelope.response)
        list_present, total, entries, list_error = _read_flow_list(envelope.response)
        error = fault_error or list_error
        if error is not None:
            outcome, detail, total, entries = ParseOutcome.INVALID_CONTENT, error, None, ()
    return FlowListResponse(
        operation=LIST_OPERATION,
        endpoint=endpoint,
        http_status=http_status,
        content_length=_content_length(headers),
        parse_outcome=outcome,
        parse_detail=detail,
        fault=fault,
        soap_fault=envelope.soap_fault,
        list_present=list_present,
        tot_restituiti=total,
        entries=entries,
    )


def parse_flow_response(
    endpoint: str,
    flow_id: str,
    http_status: int,
    root: Optional[ET.Element],
    headers: Any = None,
) -> FlowResponse:
    """Build a ``FlowResponse`` from a namespace-stripped (or Clark) XML root."""
    envelope = _read_envelope(FLOW_OPERATION, root)
    outcome, detail = envelope.outcome, envelope.detail
    fault = None
    content = None
    if envelope.response is not None:
        fault, fault_error = _read_application_fault(envelope.response)
        content, content_error = _read_flow_content(envelope.response)
        error = fault_error or content_error
        if error is not None:
            outcome, detail, content = ParseOutcome.INVALID_CONTENT, error, None
    return FlowResponse(
        operation=FLOW_OPERATION,
        endpoint=endpoint,
        http_status=http_status,
        content_length=_content_length(headers),
        parse_outcome=outcome,
        parse_detail=detail,
        fault=fault,
        soap_fault=envelope.soap_fault,
        flow_id=flow_id,
        xml_rendicontazione=content,
    )


def _send(sender: Sender, service_config: Any, operation: str, body: str, endpoint: str) -> Any:
    """Call the sender, translating ``SoapClientError`` into the module error."""
    try:
        return sender(service_config, operation, body)
    except LegacySoapTransportError:
        raise
    except SoapClientError as exc:
        raise LegacySoapTransportError(operation, endpoint, exc) from exc


def request_flow_list(
    service_config: Any,
    credentials: EcCredentials,
    organization: Optional[str] = None,
    psp: Optional[str] = None,
    *,
    sender: Sender = send_raw_soap_request,
) -> FlowListResponse:
    """Send ``nodoChiediElencoFlussiRendicontazione`` once and read the response.

    Raises ValueError (invalid input, before any call) and
    LegacySoapTransportError (transport failure). Faults are returned as data.
    """
    body = build_list_envelope(credentials, organization, psp)
    endpoint = describe_endpoint(_config_url(service_config))
    status, root, headers = _send(sender, service_config, LIST_OPERATION, body, endpoint)
    return parse_flow_list_response(endpoint, status, root, headers)


def request_flow(
    service_config: Any,
    credentials: EcCredentials,
    flow_id: str,
    organization: Optional[str] = None,
    psp: Optional[str] = None,
    *,
    sender: Sender = send_raw_soap_request,
) -> FlowResponse:
    """Send ``nodoChiediFlussoRendicontazione`` once and read the response.

    Raises ValueError (invalid input, before any call) and
    LegacySoapTransportError (transport failure). Faults are returned as data;
    the base64 content is kept raw (decoding belongs to M07).
    """
    body = build_flow_envelope(credentials, flow_id, organization, psp)
    endpoint = describe_endpoint(_config_url(service_config))
    status, root, headers = _send(sender, service_config, FLOW_OPERATION, body, endpoint)
    return parse_flow_response(endpoint, flow_id, status, root, headers)


# --------------------------------------------------------------------------
# Guard (plan §3.5) and messages (plan §3.8)
# --------------------------------------------------------------------------


def is_usable_response(result: LegacyResponse) -> bool:
    """True when HTTP is 200, parsing is ``ok`` and no fault of any kind is present."""
    return (
        result.http_status == 200
        and result.parse_outcome is ParseOutcome.OK
        and result.fault is None
        and result.soap_fault is None
    )


def _one_line(value: Optional[str], limit: int = _DETAIL_LIMIT) -> str:
    """Collapse whitespace and truncate a server value for a one-line message."""
    if value is None:
        return "assente"
    text = " ".join(str(value).split())
    return text if len(text) <= limit else text[:limit] + "..."


def _where(result: LegacyResponse) -> str:
    """Return the location part of a guard message (operation, endpoint, flow)."""
    where = f"operazione={result.operation} endpoint={result.endpoint}"
    if isinstance(result, FlowResponse):
        where += f" flusso={_one_line(result.flow_id, 80)}"
    return where


def _unusable_message(result: LegacyResponse) -> str:
    """Return the guard message body: what was expected, what was found, where."""
    found = [f"HTTP {result.http_status}", f"esito di parsing {result.parse_outcome.value}"]
    if result.parse_detail:
        found.append(f"dettaglio={_one_line(result.parse_detail)}")
    if result.fault is not None:
        found.append(f"faultCode={_one_line(result.fault.fault_code)}")
        found.append(f"faultString={_one_line(result.fault.fault_string)}")
    if result.soap_fault is not None:
        found.append(f"SOAP faultcode={_one_line(result.soap_fault.faultcode)}")
        found.append(f"SOAP faultstring={_one_line(result.soap_fault.faultstring)}")
    if result.fault is None and result.soap_fault is None:
        found.append("nessun fault")
    return (
        f"risposta legacy non utilizzabile | {_where(result)} "
        f"| atteso=HTTP 200, esito di parsing ok, nessun fault | trovato={', '.join(found)}"
    )


def require_usable_response(result: LegacyResponse, *, secrets: Iterable[str] = ()) -> LegacyResponse:
    """Return ``result`` if usable, otherwise raise ``GuardViolation``.

    Unusable means HTTP other than 200, parse outcome other than ``ok``, or an
    application/SOAP fault. ``secrets`` are masked in the message as a defence
    against servers echoing them back in fault texts.
    """
    if is_usable_response(result):
        return result
    raise GuardViolation(obfuscate_secrets(_unusable_message(result), secrets))


def _guard_secrets(service_config: Any, credentials: EcCredentials) -> Tuple[str, ...]:
    """Collect the password and the configured gateway key value to mask.

    Only the ``Ocp-Apim-Subscription-Key`` header is taken: masking short,
    non-secret header values literally would corrupt the message.
    """
    secrets: List[str] = [credentials.password]
    if isinstance(service_config, Mapping):
        headers = service_config.get("extra_headers")
    else:
        headers = getattr(service_config, "extra_headers", None)
    if isinstance(headers, Mapping):
        secrets.extend(
            value
            for name, value in headers.items()
            if isinstance(name, str) and name.lower() == GATEWAY_KEY_HEADER.lower() and isinstance(value, str)
        )
    return tuple(secrets)


def _transport_guard_message(exc: LegacySoapTransportError) -> str:
    """Return the guard message for a transport failure (types only, no text)."""
    found = exc.original_type + (f" (causa {exc.cause_type})" if exc.cause_type else "")
    return (
        f"errore di trasporto | operazione={exc.operation} endpoint={exc.endpoint} "
        f"| atteso=risposta HTTP | trovato={found}"
    )


def request_flow_list_or_guard(
    service_config: Any,
    credentials: EcCredentials,
    organization: Optional[str] = None,
    psp: Optional[str] = None,
    *,
    sender: Sender = send_raw_soap_request,
) -> FlowListResponse:
    """Like ``request_flow_list`` but raise ``GuardViolation`` for unusable outcomes.

    Transport errors, HTTP other than 200, non-``ok`` parsing and faults become
    ``[TEST NON VALIDO]``; ValueError for invalid input still propagates. The
    password and the configured gateway key are masked in the message.
    """
    try:
        result = request_flow_list(service_config, credentials, organization, psp, sender=sender)
    except LegacySoapTransportError as exc:
        secrets = _guard_secrets(service_config, credentials)
        raise GuardViolation(obfuscate_secrets(_transport_guard_message(exc), secrets)) from exc
    require_usable_response(result, secrets=_guard_secrets(service_config, credentials))
    return result


def request_flow_or_guard(
    service_config: Any,
    credentials: EcCredentials,
    flow_id: str,
    organization: Optional[str] = None,
    psp: Optional[str] = None,
    *,
    sender: Sender = send_raw_soap_request,
) -> FlowResponse:
    """Like ``request_flow`` but raise ``GuardViolation`` for unusable outcomes.

    Same rules and masking as ``request_flow_list_or_guard``.
    """
    try:
        result = request_flow(service_config, credentials, flow_id, organization, psp, sender=sender)
    except LegacySoapTransportError as exc:
        secrets = _guard_secrets(service_config, credentials)
        raise GuardViolation(obfuscate_secrets(_transport_guard_message(exc), secrets)) from exc
    require_usable_response(result, secrets=_guard_secrets(service_config, credentials))
    return result


# --------------------------------------------------------------------------
# Obfuscation for logs and attachments
# --------------------------------------------------------------------------

_TAG_PREFIX = r"(?:[A-Za-z_][\w.\-]*:)?"
_PASSWORD_TAG = re.compile(
    rf"(<{_TAG_PREFIX}password(?:\s[^<>]*?)?(?<!/)>)(.*?)(</{_TAG_PREFIX}password\s*>)",
    re.IGNORECASE | re.DOTALL,
)
_PASSWORD_QUOTED = re.compile(
    r"""(["'])(password)\1(\s*:\s*)(["'])((?:\\.|(?!\4)[^\\])*)\4""",
    re.IGNORECASE | re.DOTALL,
)
_KEY_NAME = r"Ocp-Apim-Subscription-Key"
_KEY_QUOTED = re.compile(
    rf"""(["'])({_KEY_NAME})\1(\s*:\s*)(["'])((?:\\.|(?!\4)[^\\])*)\4""",
    re.IGNORECASE | re.DOTALL,
)
_KEY_COMMA = re.compile(rf"""({_KEY_NAME}["']?[ \t]*,[ \t]*)[^)\r\n]*(\))""", re.IGNORECASE)
_KEY_EQUALS = re.compile(rf"""({_KEY_NAME}[ \t]*=[ \t]*["']?)[^&\s,;"')]+""", re.IGNORECASE)
# Header form: a quoted value, or an unquoted value up to the end of the line
# that stops at quotes/backslashes so that masking inside a JSON string value
# keeps the JSON line valid.
_KEY_HEADER = re.compile(
    rf"""(?<![\w-])({_KEY_NAME}[ \t]*:[ \t]*)"""
    r"""(?:"[^"\r\n]*"|'[^'\r\n]*'|\\"[^"\\\r\n]*\\"|[^\s"'\\][^\r\n"'\\]*)""",
    re.IGNORECASE,
)
_QUERY_KEY = re.compile(r"""((?<![\w-])subscription-key[ \t]*=[ \t]*)[^&\s"'#]+""", re.IGNORECASE)


def _secret_variants(secret: str) -> List[str]:
    """Return the literal, XML-escaped and JSON-escaped forms of a secret."""
    variants = {
        secret,
        _escape(secret),
        json.dumps(secret)[1:-1],
        json.dumps(secret, ensure_ascii=False)[1:-1],
    }
    return [variant for variant in variants if variant]


def obfuscate_secrets(text: str, extra_secrets: Iterable[Optional[str]] = ()) -> str:
    """Mask passwords and gateway keys in ``text`` destined to logs/attachments.

    Masks (with ``***``): the content of any ``password`` element (any prefix,
    attributes such as ``xmlns=""``, multi-line, non-greedy, every occurrence);
    ``"password": "..."``/``'password': '...'``; ``Ocp-Apim-Subscription-Key``
    values (case-insensitive) as ``Name: value`` (quoted value, or the rest of
    the line up to a quote/backslash), ``'Name': 'value'``/``"Name": "value"``,
    ``Name=value``, the WISP form ``Name,value)``; ``subscription-key=value``
    query parameters. Then every literal occurrence of the non-empty strings in
    ``extra_secrets`` (also in XML/JSON-escaped form) is replaced. A single
    string passed as ``extra_secrets`` is treated as one secret. Very short
    secrets mask every occurrence of that text, so pass only real secrets.
    Raises TypeError for non-str text.
    """
    if not isinstance(text, str):
        raise TypeError(f"text must be a string (found {type(text).__name__})")
    result = _PASSWORD_TAG.sub(lambda m: m.group(1) + MASK + m.group(3), text)
    result = _PASSWORD_QUOTED.sub(
        lambda m: f"{m.group(1)}{m.group(2)}{m.group(1)}{m.group(3)}{m.group(4)}{MASK}{m.group(4)}", result
    )
    result = _KEY_QUOTED.sub(
        lambda m: f"{m.group(1)}{m.group(2)}{m.group(1)}{m.group(3)}{m.group(4)}{MASK}{m.group(4)}", result
    )
    result = _KEY_COMMA.sub(lambda m: m.group(1) + MASK + m.group(2), result)
    result = _KEY_EQUALS.sub(lambda m: m.group(1) + MASK, result)
    result = _KEY_HEADER.sub(lambda m: m.group(1) + MASK, result)
    result = _QUERY_KEY.sub(lambda m: m.group(1) + MASK, result)
    secrets: Iterable[Optional[str]] = (extra_secrets,) if isinstance(extra_secrets, str) else extra_secrets
    literals = set()
    for secret in secrets:
        if isinstance(secret, str) and secret != "":
            literals.update(_secret_variants(secret))
    for literal in sorted(literals, key=len, reverse=True):
        result = result.replace(literal, MASK)
    return result


__all__ = [
    "SOAP_ENVELOPE_NAMESPACE",
    "NODE_FOR_PA_NAMESPACE",
    "BODY_PREFIX",
    "LIST_OPERATION",
    "FLOW_OPERATION",
    "GATEWAY_KEY_HEADER",
    "MASK",
    "Sender",
    "ParseOutcome",
    "LegacySoapTransportError",
    "EcCredentials",
    "ApplicationFault",
    "SoapEnvelopeFault",
    "FlowListEntry",
    "LegacyResponse",
    "FlowListResponse",
    "FlowResponse",
    "validate_text35",
    "validate_password",
    "validate_flow_id",
    "validate_credentials",
    "build_list_envelope",
    "build_flow_envelope",
    "describe_endpoint",
    "parse_flow_list_response",
    "parse_flow_response",
    "request_flow_list",
    "request_flow",
    "is_usable_response",
    "require_usable_response",
    "request_flow_list_or_guard",
    "request_flow_or_guard",
    "obfuscate_secrets",
]
