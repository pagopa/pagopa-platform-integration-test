"""Idempotent publication of one fdr-hybrid dataset flow on FDR3, PSP side (activity F10).

Purpose: ``publish_flow`` publishes on FDR3 one flow built by
``flow_rules.build_flow`` and verifies it with a read-back (plan §3.3). A flow
already published at revision 1 and equal to the dataset is skipped; a flow
that is present but different is never touched. ``publish_daily_flows.py`` is
the command-line caller (one ``publish_flow`` call per dataset row).

``sys.path`` requirements: the module is loaded as a top-level module
(``import fdr3_publisher``), like ``legacy_soap.py``. The suite ``utility``
folder must be on ``sys.path`` (for ``flow_rules``) and, when ``publish_flow``
runs, the repository root too (for ``src.integration.fdr3.utils_fdr``). The
caller takes care of that: the CLI bootstrap, or the unit-test conftest with
``python -m pytest`` launched from the repository root.

Imports: at module level only the standard library and ``flow_rules``;
importing has no side effects (no configuration, network, clock, environment
or logging access). ``DEFAULT_ENDPOINTS`` and ``perform_fdr_action`` are
imported lazily inside ``publish_flow`` because
``src.integration.fdr3.utils_fdr`` imports ``src.utility.rest.rest_client``,
which runs ``truststore.inject_into_ssl()`` and imports allure at import time:
the offline dry-run of the CLI and the pure helpers below must not trigger it.

State machine of ``publish_flow`` (no call is ever retried; the first
unexpected outcome stops the row with action ``failed``):

0. Before any call: inputs validated (``flow.fdr`` non-empty and equal to the id
   rebuilt from flow date, ``identity.psp`` and row key; totals and dates
   consistent), both request bodies serialized, and all six endpoint paths of
   ``DEFAULT_ENDPOINTS`` resolved strictly with ``psp``, ``organization``,
   ``flow_name`` (= ``flow.fdr``) and ``revision`` (``"1"``). An unknown
   ``#name#``/``$name$`` token, an empty value or a value that is not a plain
   path segment (``PATH_SEGMENT_PATTERN``) raises ``ValueError``:
   ``perform_fdr_action`` would silently replace it with an empty string (RI-17).
1. ``recupero fdr pubblicato`` (revision 1). HTTP 200 with a JSON object: equal
   to the dataset -> ``already-published``; different -> ``failed`` without
   writing. HTTP 404 -> step 2. Anything else (other status, exception, body
   that is not JSON or not a JSON object) -> ``failed`` without writing.
2. ``recupero fdr creato``. HTTP 200 (draft of a previous run) ->
   ``cancellazione flusso`` (expected 200, as in fdr3 FEAT_003), then step 3;
   HTTP 404 -> step 3; anything else -> ``failed``.
3. ``creazione di una nuova struttura di flusso`` (201), ``aggiunta pagamenti``
   with all the payments in one request (200), ``pubblicazione`` (200), then the
   read-back ``recupero fdr pubblicato`` (200, JSON object equal to the
   dataset) -> ``published``; anything else -> ``failed``.

Calls without body go through exactly
``perform_fdr_action(client, <operation>, flow_name=<fdr>, context=SimpleNamespace(vars={psp, organization, revision}))``:
never ``expected_status`` (it puts ``response.text`` in an ``AssertionError``),
``checks`` (float comparison), ``payload_override``, ``endpoints``,
``query_params`` or ``headers``. The two calls with body use the same client
directly, ``client.request(method, path, data=<UTF-8 JSON bytes>,
headers={"Content-Type": "application/json"})``, with the text produced by
``serialize_json`` (amounts as JSON numbers with exactly two decimals, e.g.
``"pay":100.00``): ``perform_fdr_action`` passes the body as ``json=`` to
``requests``, which cannot serialize ``Decimal`` and would write a float as
``100.0`` (the FDR1 XSD wants ``\\d+\\.\\d{2}``).

Responses are read from ``response.content`` with
``json.loads(..., parse_float=Decimal)``; ``NaN``/``Infinity`` make the body not
analysable. No comparison goes through ``float``.

Diagnostics follow plan §3.8: one line per difference,
``[PUBLISHER] <campo> | flusso=<fdr> riga=<Rnn> | atteso=<valore> | trovato=<valore>``,
all the differences together. Results and messages never contain request or
response bodies, the subscription key or ``channel_password``; an exception is
recorded only by its type name (its message may contain URLs or data).

Known limits (M05): the published payments are not compared (only header fields
and totals); no retry, so a write whose response is lost (e.g. a timeout) ends
the row as ``failed`` and the next run resolves it (draft deleted and
recreated, or flow found published and compared).
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from decimal import Decimal
from types import SimpleNamespace
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple, Union

from flow_rules import FlowDefinition, GuardViolation, build_flow_id, format_amount

PUBLISHER_PREFIX = "[PUBLISHER]"
ABSENT = "<assente>"

ACTION_PUBLISHED = "published"
ACTION_ALREADY_PUBLISHED = "already-published"
ACTION_PLANNED = "planned"
ACTION_FAILED = "failed"
OUTCOME_OK = "ok"
OUTCOME_KO = "ko"

# Exact keys of src.integration.fdr3.utils_fdr.DEFAULT_ENDPOINTS.
OP_READ_PUBLISHED = "recupero fdr pubblicato"
OP_READ_DRAFT = "recupero fdr creato"
OP_DELETE_DRAFT = "cancellazione flusso"
OP_CREATE = "creazione di una nuova struttura di flusso"
OP_ADD_PAYMENTS = "aggiunta pagamenti"
OP_PUBLISH = "pubblicazione"

# Descriptive plan for the dry-run: "<operation> | <condition>", in call order.
PLANNED_OPERATIONS: Tuple[str, ...] = (
    f"{OP_READ_PUBLISHED} | revisione 1; se presente: confronto con il dataset e nessuna scrittura",
    f"{OP_READ_DRAFT} | solo se il flusso pubblicato e' assente (404)",
    f"{OP_DELETE_DRAFT} | solo se esiste una bozza (200), atteso 200",
    f"{OP_CREATE} | atteso 201",
    f"{OP_ADD_PAYMENTS} | tutti i pagamenti in una sola richiesta, atteso 200",
    f"{OP_PUBLISH} | atteso 200",
    f"{OP_READ_PUBLISHED} | lettura di ritorno, atteso 200 e contenuto uguale al dataset",
)

# Values substituted in the endpoint paths must be plain path segments
# (RFC 3986 unreserved characters): no '/', '?', '#', '$', '%' or spaces.
PATH_SEGMENT_PATTERN = re.compile(r"[A-Za-z0-9._~-]+")
JSON_CONTENT_TYPE = "application/json"
PUBLISHED_REVISION = 1
PUBLISHED_STATUS = "PUBLISHED"

_ENDPOINT_OPERATIONS: Tuple[str, ...] = (
    OP_READ_PUBLISHED,
    OP_READ_DRAFT,
    OP_DELETE_DRAFT,
    OP_CREATE,
    OP_ADD_PAYMENTS,
    OP_PUBLISH,
)
_REVISION_TEXT = str(PUBLISHED_REVISION)

# Fixed values of the fdr3 creation template (src/integration/fdr3/payloads.yaml).
_SENDER_TYPE = "LEGAL_PERSON"
_SENDER_ID = "SELBIT2B"
_SENDER_PSP_NAME = "Bank"
_RECEIVER_ID = "APPBIT2B"
_RECEIVER_ORGANIZATION_NAME = "Comune di XYZ"
_REGULATION = "SEPA - Bonifico xzy"
_BIC_CODE_POURING_BANK = "UNCRITMMXXX"

_MAX_RENDERED = 64
_MISSING = object()
_EPOCH = datetime(1970, 1, 1)
_DOLLAR_TOKEN = re.compile(r"\$(.+?)\$")
_HASH_TOKEN = re.compile(r"#(.+?)#")
# ASCII digits only ([0-9], not \d which also matches other Unicode digits).
_INSTANT_TEXT = re.compile(
    r"([0-9]{4})-([0-9]{2})-([0-9]{2})T([0-9]{2}):([0-9]{2}):([0-9]{2})"
    r"(?:\.([0-9]{1,9}))?"
    r"(Z|[+-][0-9]{2}:[0-9]{2})?"
)
_CALENDAR_DAY_TEXT = re.compile(r"([0-9]{4})-([0-9]{2})-([0-9]{2})")

PerformAction = Callable[..., Any]


# --------------------------------------------------------------------------
# Types
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class PublisherIdentity:
    """Sender/receiver identifiers used to publish; the password is hidden from repr.

    Every field must be a string that is not empty after strip; otherwise
    ``ValueError`` names the field and never the value. Placeholder and
    unresolved-secret rules belong to the CLI (``channel_password`` may be
    ``PLACEHOLDER``, decision of 14/12/2026).
    """

    psp: str
    organization: str
    broker_psp: str
    channel: str
    channel_password: str = field(repr=False)

    def __post_init__(self) -> None:
        """Reject non-string or blank fields without echoing their value."""
        for name in ("psp", "organization", "broker_psp", "channel", "channel_password"):
            value = getattr(self, name)
            if not isinstance(value, str) or value.strip() == "":
                raise ValueError(f"PublisherIdentity.{name} must be a non-empty string")


@dataclass(frozen=True)
class OperationRecord:
    """One performed call: HTTP status as int, or only the exception type name."""

    operation: str
    status: Union[int, str]


@dataclass(frozen=True)
class RowResult:
    """Outcome of one dataset row; it never holds bodies or secrets."""

    key: str
    fdr: str
    flow_date: str
    tot_payments: int
    sum_payments: str
    action: str
    operations: Tuple[OperationRecord, ...]
    message: Optional[str]

    @classmethod
    def for_flow(
        cls,
        flow: FlowDefinition,
        action: str,
        operations: Sequence[OperationRecord] = (),
        message: Optional[str] = None,
    ) -> "RowResult":
        """Build a result carrying the identifying fields of ``flow``.

        ``sum_payments`` is rendered with ``format_amount`` (ValueError for an
        amount with more than two decimals).
        """
        return cls(
            key=flow.key,
            fdr=flow.fdr,
            flow_date=flow.flow_date.isoformat(),
            tot_payments=flow.tot_payments,
            sum_payments=format_amount(flow.sum_payments),
            action=action,
            operations=tuple(operations),
            message=message,
        )

    @property
    def outcome(self) -> str:
        """Return ``ko`` for a failed row, ``ok`` otherwise."""
        return OUTCOME_KO if self.action == ACTION_FAILED else OUTCOME_OK

    def to_record(self) -> Dict[str, Any]:
        """Return the JSON-ready output record (fixed keys, operations as dicts)."""
        return {
            "row": self.key,
            "fdr": self.fdr,
            "flow_date": self.flow_date,
            "action": self.action,
            "tot_payments": self.tot_payments,
            "sum_payments": self.sum_payments,
            "operations": [
                {"operation": record.operation, "status": record.status} for record in self.operations
            ],
            "outcome": self.outcome,
            "message": self.message,
        }


# --------------------------------------------------------------------------
# Serialization and payloads
# --------------------------------------------------------------------------


def serialize_json(payload: Any) -> str:
    """Return compact, deterministic JSON text for ``payload``.

    Separators without spaces, ``ensure_ascii`` strings, mapping insertion
    order. ``Decimal`` becomes a JSON number with exactly two decimals via
    ``format_amount`` (its ``ValueError`` for more than two decimals or
    non-finite values propagates); ``bool`` becomes ``true``/``false``; ``int``
    its digits; ``None`` ``null``; mappings with ``str`` keys objects; lists and
    tuples arrays. ``float`` is never accepted and, like any other type, raises
    ``TypeError``.
    """
    return _serialize(payload)


def _serialize(value: Any) -> str:
    """Serialize one value recursively (see ``serialize_json``)."""
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, float):
        raise TypeError("float values are not accepted: use Decimal for amounts")
    if isinstance(value, Decimal):
        return format_amount(value)
    if isinstance(value, int):
        return str(int(value))
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=True)
    if isinstance(value, Mapping):
        members: List[str] = []
        for key, item in value.items():
            if not isinstance(key, str):
                raise TypeError(f"JSON object keys must be strings (found {type(key).__name__})")
            members.append(f"{json.dumps(key, ensure_ascii=True)}:{_serialize(item)}")
        return "{" + ",".join(members) + "}"
    if isinstance(value, (list, tuple)):
        return "[" + ",".join(_serialize(item) for item in value) + "]"
    raise TypeError(f"values of type {type(value).__name__} are not serializable here")


def _require_flow(flow: Any) -> FlowDefinition:
    """Return ``flow`` if it is a FlowDefinition, otherwise raise TypeError."""
    if not isinstance(flow, FlowDefinition):
        raise TypeError(f"flow must be a FlowDefinition (found {type(flow).__name__})")
    return flow


def _require_identity(identity: Any) -> PublisherIdentity:
    """Return ``identity`` if it is a PublisherIdentity, otherwise raise TypeError."""
    if not isinstance(identity, PublisherIdentity):
        raise TypeError(f"identity must be a PublisherIdentity (found {type(identity).__name__})")
    return identity


def build_create_payload(flow: FlowDefinition, identity: PublisherIdentity) -> Dict[str, Any]:
    """Return the creation body (fdr3 template values, ``regulationDate`` as a day).

    Keys in this order: ``fdr``, ``fdrDate``, ``sender`` (``password`` =
    ``identity.channel_password`` as configured, ``PLACEHOLDER`` included),
    ``receiver``, ``regulation``, ``regulationDate``, ``bicCodePouringBank``,
    ``totPayments`` (int), ``sumPayments`` (Decimal). The result contains the
    password: serialize it only into the request body, never into output.
    """
    flow = _require_flow(flow)
    identity = _require_identity(identity)
    return {
        "fdr": flow.fdr,
        "fdrDate": flow.fdr_date,
        "sender": {
            "type": _SENDER_TYPE,
            "id": _SENDER_ID,
            "pspId": identity.psp,
            "pspName": _SENDER_PSP_NAME,
            "pspBrokerId": identity.broker_psp,
            "channelId": identity.channel,
            "password": identity.channel_password,
        },
        "receiver": {
            "id": _RECEIVER_ID,
            "organizationId": identity.organization,
            "organizationName": _RECEIVER_ORGANIZATION_NAME,
        },
        "regulation": _REGULATION,
        "regulationDate": flow.regulation_date,
        "bicCodePouringBank": _BIC_CODE_POURING_BANK,
        "totPayments": flow.tot_payments,
        "sumPayments": flow.sum_payments,
    }


def build_payments_payload(flow: FlowDefinition) -> Dict[str, Any]:
    """Return the body adding every payment of ``flow`` in one request.

    ``{"payments": [{"index", "iuv", "iur", "idTransfer", "pay", "payStatus",
    "payDate"}, ...]}`` in this key order; ``pay`` stays a ``Decimal``.
    """
    flow = _require_flow(flow)
    return {
        "payments": [
            {
                "index": payment.index,
                "iuv": payment.iuv,
                "iur": payment.iur,
                "idTransfer": payment.transfer_index,
                "pay": payment.amount,
                "payStatus": payment.pay_status,
                "payDate": payment.pay_date,
            }
            for payment in flow.payments
        ]
    }


# --------------------------------------------------------------------------
# Comparison with the dataset
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class _Instant:
    """Parsed date-time: wall clock, fractional seconds and optional UTC offset."""

    wall: datetime
    fraction: Decimal
    offset: Optional[timedelta]


def _parse_instant(value: Any) -> Optional[_Instant]:
    """Parse ``YYYY-MM-DDThh:mm:ss(.f{1,9})?(Z|+hh:mm|-hh:mm)?`` strictly; None if invalid."""
    if not isinstance(value, str):
        return None
    match = _INSTANT_TEXT.fullmatch(value)
    if match is None:
        return None
    year, month, day, hour, minute, second, fraction, zone = match.groups()
    try:
        wall = datetime(int(year), int(month), int(day), int(hour), int(minute), int(second))
    except ValueError:
        return None
    offset: Optional[timedelta] = None
    if zone == "Z":
        offset = timedelta(0)
    elif zone is not None:
        hours, minutes = int(zone[1:3]), int(zone[4:6])
        if hours > 23 or minutes > 59:
            return None
        offset = timedelta(hours=hours, minutes=minutes)
        if zone[0] == "-":
            offset = -offset
    return _Instant(wall=wall, fraction=Decimal("0." + fraction) if fraction else Decimal(0), offset=offset)


def _utc_seconds(instant: _Instant) -> Decimal:
    """Return exact seconds since 1970-01-01T00:00:00Z (OverflowError at the calendar edges)."""
    if instant.offset is None:
        raise ValueError("instant without offset cannot be placed in UTC")
    delta = (instant.wall - instant.offset) - _EPOCH
    return Decimal(delta.days * 86400 + delta.seconds) + instant.fraction


def _plain_decimal(value: Decimal) -> str:
    """Return ``value`` without exponent and trailing zeros (``30``, ``0.5``)."""
    return format(value.normalize(), "f")


def _format_difference(seconds: Decimal) -> str:
    """Return a signed ``+HhMMm`` difference, with ``SSs`` appended for sub-minute parts."""
    sign = "-" if seconds < 0 else "+"
    magnitude = -seconds if seconds < 0 else seconds
    whole = int(magnitude)
    hours, remainder = divmod(whole, 3600)
    minutes, secs = divmod(remainder, 60)
    text = f"{sign}{hours}h{minutes:02d}m"
    rest = (magnitude - whole) + secs
    if rest:
        text += f"{_plain_decimal(rest)}s"
    return text


def _calendar_day(value: Any) -> Optional[date]:
    """Return the date of a strict ``YYYY-MM-DD`` string, None for any other form."""
    if not isinstance(value, str):
        return None
    match = _CALENDAR_DAY_TEXT.fullmatch(value)
    if match is None:
        return None
    try:
        return date(int(match.group(1)), int(match.group(2)), int(match.group(3)))
    except ValueError:
        return None


def _shorten(text: str) -> str:
    """Replace CR/LF with spaces and truncate to 64 characters plus ``...``."""
    single_line = text.replace("\r", " ").replace("\n", " ")
    if len(single_line) <= _MAX_RENDERED:
        return single_line
    return single_line[:_MAX_RENDERED] + "..."


def _render(value: Any) -> str:
    """Render a found JSON value for a message, never dumping nested content."""
    if value is _MISSING:
        return ABSENT
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, Mapping):
        return "<oggetto>"
    if isinstance(value, (list, tuple)):
        return "<lista>"
    if isinstance(value, str):
        return _shorten(value)
    if isinstance(value, (int, float, Decimal)):
        return _shorten(str(value))
    return f"<{type(value).__name__}>"


def _render_numeric(value: Any) -> str:
    """Render a value found where a JSON number is expected; flags a string."""
    rendered = _render(value)
    return f"{rendered} (stringa)" if isinstance(value, str) else rendered


def _is_json_int(value: Any, expected: int) -> bool:
    """True when ``value`` is an int (not bool) equal to ``expected``."""
    return isinstance(value, int) and not isinstance(value, bool) and value == expected


def _is_json_amount(value: Any, expected: Decimal) -> bool:
    """True when ``value`` is a finite Decimal or an int (not bool) numerically equal to ``expected``."""
    if isinstance(value, bool):
        return False
    if isinstance(value, Decimal):
        return value.is_finite() and value == expected
    if isinstance(value, int):
        return Decimal(value) == expected
    return False


def _expected_instant(flow: FlowDefinition) -> _Instant:
    """Return the parsed ``flow.fdr_date`` (ValueError if it is not an instant with offset)."""
    instant = _parse_instant(flow.fdr_date)
    if instant is None or instant.offset is None:
        raise ValueError("flow.fdr_date must be an instant with Z or a UTC offset")
    return instant


def _expected_day(flow: FlowDefinition) -> date:
    """Return the parsed ``flow.regulation_date`` (ValueError if it is not YYYY-MM-DD)."""
    day = _calendar_day(flow.regulation_date)
    if day is None:
        raise ValueError("flow.regulation_date must be a valid YYYY-MM-DD day")
    return day


def _instant_mismatch(expected: _Instant, found: Any) -> Optional[str]:
    """Return None when ``found`` is the same instant, otherwise the ``trovato`` text."""
    parsed = _parse_instant(found)
    if parsed is None:
        return _render(found)
    if parsed.offset is None:
        return f"{_render(found)} (non confrontabili: uno dei due senza offset)"
    try:
        difference = _utc_seconds(parsed) - _utc_seconds(expected)
    except OverflowError:
        return _render(found)
    if difference == 0:
        return None
    return f"{_render(found)} (differenza {_format_difference(difference)})"


def compare_published(flow: FlowDefinition, body: Mapping[str, Any]) -> List[str]:
    """Return one line per difference between a published FDR3 body and ``flow``.

    An empty list means equal. Every field is checked (no stop at the first
    difference), in this order: ``fdr`` (string), ``revision`` (int 1, bool
    excluded), ``status`` (``PUBLISHED``), ``totPayments`` and
    ``computedTotPayments`` (int equal to ``flow.tot_payments``),
    ``sumPayments`` and ``computedSumPayments`` (JSON number, i.e. Decimal or
    int, numerically equal to ``flow.sum_payments``: ``300.0`` equals
    ``300.00``), ``fdrDate`` as an instant (with ``Z``/offset compared in UTC,
    a non-zero fraction is a difference; without offset always a difference,
    no timezone assumption) and ``regulationDate`` as a strict ``YYYY-MM-DD``
    calendar day.

    Line format: ``[PUBLISHER] <campo> | flusso=<fdr> riga=<Rnn> |
    atteso=<valore> | trovato=<valore>``; an absent field is ``<assente>``.
    Found strings are unquoted, single-line, truncated to 64 characters; a
    string where a number is expected gets `` (stringa)``; objects and lists
    are ``<oggetto>``/``<lista>``. Other fields of ``body`` (e.g. ``sender``,
    which may echo the password) are never read.
    Raises TypeError for a non-mapping body and ValueError for an invalid flow.
    """
    flow = _require_flow(flow)
    if not isinstance(body, Mapping):
        raise TypeError(f"body must be a mapping (found {type(body).__name__})")
    expected_instant = _expected_instant(flow)
    expected_day = _expected_day(flow)
    expected_sum = format_amount(flow.sum_payments)
    where = f"flusso={flow.fdr} riga={flow.key}"
    lines: List[str] = []

    def add(field_name: str, expected: str, found: str) -> None:
        """Append one difference line in the fixed §3.8 form."""
        lines.append(f"{PUBLISHER_PREFIX} {field_name} | {where} | atteso={expected} | trovato={found}")

    found = body.get("fdr", _MISSING)
    if not (isinstance(found, str) and found == flow.fdr):
        add("fdr", flow.fdr, _render(found))

    found = body.get("revision", _MISSING)
    if not _is_json_int(found, PUBLISHED_REVISION):
        add("revision", str(PUBLISHED_REVISION), _render_numeric(found))

    found = body.get("status", _MISSING)
    if not (isinstance(found, str) and found == PUBLISHED_STATUS):
        add("status", PUBLISHED_STATUS, _render(found))

    for name in ("totPayments", "computedTotPayments"):
        found = body.get(name, _MISSING)
        if not _is_json_int(found, flow.tot_payments):
            add(name, str(flow.tot_payments), _render_numeric(found))

    for name in ("sumPayments", "computedSumPayments"):
        found = body.get(name, _MISSING)
        if not _is_json_amount(found, flow.sum_payments):
            add(name, expected_sum, _render_numeric(found))

    found = body.get("fdrDate", _MISSING)
    mismatch = _instant_mismatch(expected_instant, found)
    if mismatch is not None:
        add("fdrDate", flow.fdr_date, mismatch)

    found = body.get("regulationDate", _MISSING)
    if _calendar_day(found) != expected_day:
        add("regulationDate", flow.regulation_date, _render(found))

    return lines


# --------------------------------------------------------------------------
# Pre-call validation and strict path resolution
# --------------------------------------------------------------------------


def _validate_flow(flow: FlowDefinition, identity: PublisherIdentity) -> None:
    """Check the flow invariants needed before any call (ValueError, no values echoed)."""
    if not isinstance(flow.fdr, str) or flow.fdr.strip() == "":
        raise ValueError("flow.fdr must be a non-empty string")
    try:
        rebuilt = build_flow_id(flow.flow_date, identity.psp, flow.key)
    except (ValueError, GuardViolation):
        raise ValueError("flow key, flow date and identity.psp do not build a valid flow id") from None
    if flow.fdr != rebuilt:
        raise ValueError("flow.fdr differs from the id built from flow date, identity.psp and row key")
    payments = flow.payments
    if not isinstance(payments, tuple) or not payments:
        raise ValueError("flow.payments must be a non-empty tuple")
    tot = flow.tot_payments
    if isinstance(tot, bool) or not isinstance(tot, int) or tot != len(payments):
        raise ValueError("flow.tot_payments must be the number of payments")
    amounts = [payment.amount for payment in payments]
    if not all(isinstance(amount, Decimal) for amount in amounts):
        raise ValueError("every payment amount must be a Decimal")
    if not isinstance(flow.sum_payments, Decimal) or flow.sum_payments != sum(amounts, Decimal(0)):
        raise ValueError("flow.sum_payments must be the exact Decimal sum of the payment amounts")
    _expected_instant(flow)
    _expected_day(flow)


def _resolve_path(template: str, values: Mapping[str, str]) -> str:
    """Resolve ``$name$`` then ``#name#`` tokens like perform_fdr_action, but strictly.

    Raises ValueError (naming only the token) for an unknown token, a missing
    or blank value, a value that is not a plain path segment, or a leftover
    ``$``/``#`` marker.
    """

    def substitute(match: re.Match) -> str:
        """Return the value of one token or raise ValueError."""
        name = match.group(1)
        if name not in values:
            raise ValueError(f"endpoint placeholder '{name}' is unknown to the publisher")
        value = values[name]
        if not isinstance(value, str) or value.strip() == "":
            raise ValueError(f"endpoint placeholder '{name}' has no value")
        if not PATH_SEGMENT_PATTERN.fullmatch(value):
            raise ValueError(f"endpoint placeholder '{name}' has characters not allowed in a path segment")
        return value

    resolved = _HASH_TOKEN.sub(substitute, _DOLLAR_TOKEN.sub(substitute, template))
    if "$" in resolved or "#" in resolved:
        raise ValueError("endpoint template has an unbalanced placeholder marker")
    return resolved


def _resolve_endpoints(endpoints: Mapping[str, Any], values: Mapping[str, str]) -> Dict[str, Tuple[str, str]]:
    """Return ``operation -> (method, resolved path)`` for the six publisher operations."""
    resolved: Dict[str, Tuple[str, str]] = {}
    for operation in _ENDPOINT_OPERATIONS:
        entry = endpoints.get(operation)
        if (
            not isinstance(entry, (tuple, list))
            or len(entry) != 2
            or not all(isinstance(part, str) for part in entry)
        ):
            raise ValueError(f"endpoint '{operation}' is not defined as (method, path)")
        method, template = entry
        resolved[operation] = (method, _resolve_path(template, values))
    return resolved


# --------------------------------------------------------------------------
# State machine
# --------------------------------------------------------------------------


def _reject_constant(name: str) -> Any:
    """Refuse NaN/Infinity while decoding a response body."""
    raise ValueError(f"non-standard JSON constant {name}")


def _decode_json_object(response: Any) -> Optional[Dict[str, Any]]:
    """Decode ``response.content`` as a JSON object with Decimal floats; None otherwise."""
    content = getattr(response, "content", None)
    if not isinstance(content, (bytes, bytearray, str)):
        return None
    try:
        body = json.loads(content, parse_float=Decimal, parse_constant=_reject_constant)
    except (ValueError, RecursionError):
        return None
    return body if isinstance(body, dict) else None


class _RowPublication:
    """Run the state machine for one row and keep the performed operations."""

    def __init__(
        self,
        client: Any,
        flow: FlowDefinition,
        identity: PublisherIdentity,
        perform_action: PerformAction,
        paths: Mapping[str, Tuple[str, str]],
        create_body: bytes,
        payments_body: bytes,
    ) -> None:
        """Store the call inputs; no call is made here."""
        self.client = client
        self.flow = flow
        self.identity = identity
        self.perform_action = perform_action
        self.paths = paths
        self.create_body = create_body
        self.payments_body = payments_body
        self.operations: List[OperationRecord] = []
        self.where = f"flusso={flow.fdr} riga={flow.key}"

    def result(self, action: str, message: str) -> RowResult:
        """Build the row result with the operations performed so far."""
        return RowResult.for_flow(self.flow, action, self.operations, message)

    def failed(self, message: str) -> RowResult:
        """Build a failed row result."""
        return self.result(ACTION_FAILED, message)

    def unexpected(self, operation: str, expected: str, status: int) -> str:
        """Return the message for an unexpected HTTP status."""
        return (
            f"{PUBLISHER_PREFIX} stato HTTP inatteso | {self.where} | operazione={operation} "
            f"| atteso={expected} | trovato={status}"
        )

    def _call(self, operation: str, invoke: Callable[[], Any]) -> Tuple[Optional[Any], Optional[str]]:
        """Invoke one call exactly once; return (response, None) or (None, failure message)."""
        try:
            response = invoke()
            status = response.status_code
            if isinstance(status, bool) or not isinstance(status, int):
                raise TypeError("response status_code is not an integer")
        except Exception as exc:  # call boundary: only the type is kept, the row stops as failed
            name = type(exc).__name__
            self.operations.append(OperationRecord(operation, name))
            return None, (
                f"{PUBLISHER_PREFIX} errore durante la chiamata | {self.where} | operazione={operation} "
                f"| eccezione={name}"
            )
        self.operations.append(OperationRecord(operation, status))
        return response, None

    def perform(self, operation: str) -> Tuple[Optional[Any], Optional[str]]:
        """Call ``perform_action`` for an operation without body (exact keyword set)."""
        context = SimpleNamespace(
            vars={
                "psp": self.identity.psp,
                "organization": self.identity.organization,
                "revision": _REVISION_TEXT,
            }
        )
        return self._call(
            operation,
            lambda: self.perform_action(self.client, operation, flow_name=self.flow.fdr, context=context),
        )

    def send(self, operation: str, body: bytes) -> Tuple[Optional[Any], Optional[str]]:
        """Send a pre-serialized JSON body with the same client (never ``json_body``)."""
        method, path = self.paths[operation]
        return self._call(
            operation,
            lambda: self.client.request(method, path, data=body, headers={"Content-Type": JSON_CONTENT_TYPE}),
        )

    def json_object(self, operation: str, response: Any) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
        """Return the response JSON object or a failure message."""
        try:
            body = _decode_json_object(response)
        except Exception as exc:  # reading the body belongs to the call boundary
            return None, (
                f"{PUBLISHER_PREFIX} errore durante la lettura della risposta | {self.where} "
                f"| operazione={operation} | eccezione={type(exc).__name__}"
            )
        if body is None:
            return None, (
                f"{PUBLISHER_PREFIX} risposta non analizzabile come oggetto JSON | {self.where} "
                f"| operazione={operation} | stato={response.status_code}"
            )
        return body, None

    def compare(self, body: Mapping[str, Any]) -> Tuple[Optional[List[str]], Optional[str]]:
        """Compare a published body with the flow; a comparison error fails the row."""
        try:
            return compare_published(self.flow, body), None
        except Exception as exc:  # comparison boundary: the row ends failed, never silently
            return None, (
                f"{PUBLISHER_PREFIX} errore durante il confronto | {self.where} "
                f"| operazione={OP_READ_PUBLISHED} | eccezione={type(exc).__name__}"
            )

    def run(self) -> RowResult:
        """Execute steps 1-3 of the module docstring; never raises after the first call."""
        response, failure = self.perform(OP_READ_PUBLISHED)
        if failure is not None:
            return self.failed(failure)
        if response.status_code == 200:
            return self._already_present(response)
        if response.status_code != 404:
            return self.failed(self.unexpected(OP_READ_PUBLISHED, "200 o 404", response.status_code))

        response, failure = self.perform(OP_READ_DRAFT)
        if failure is not None:
            return self.failed(failure)
        if response.status_code == 200:
            response, failure = self.perform(OP_DELETE_DRAFT)
            if failure is not None:
                return self.failed(failure)
            if response.status_code != 200:
                return self.failed(self.unexpected(OP_DELETE_DRAFT, "200", response.status_code))
        elif response.status_code != 404:
            return self.failed(self.unexpected(OP_READ_DRAFT, "200 o 404", response.status_code))

        response, failure = self.send(OP_CREATE, self.create_body)
        if failure is not None:
            return self.failed(failure)
        if response.status_code != 201:
            return self.failed(self.unexpected(OP_CREATE, "201", response.status_code))

        response, failure = self.send(OP_ADD_PAYMENTS, self.payments_body)
        if failure is not None:
            return self.failed(failure)
        if response.status_code != 200:
            return self.failed(self.unexpected(OP_ADD_PAYMENTS, "200", response.status_code))

        response, failure = self.perform(OP_PUBLISH)
        if failure is not None:
            return self.failed(failure)
        if response.status_code != 200:
            return self.failed(self.unexpected(OP_PUBLISH, "200", response.status_code))

        return self._read_back()

    def _already_present(self, response: Any) -> RowResult:
        """Handle a flow already published: skip if equal, fail without writing otherwise."""
        body, failure = self.json_object(OP_READ_PUBLISHED, response)
        if failure is not None:
            return self.failed(failure)
        differences, failure = self.compare(body)
        if failure is not None:
            return self.failed(failure)
        if differences:
            header = (
                f"{PUBLISHER_PREFIX} flusso presente ma diverso dal dataset: nessuna scrittura | {self.where} "
                f"| operazione={OP_READ_PUBLISHED}"
            )
            return self.failed("\n".join([header] + differences))
        return self.result(
            ACTION_ALREADY_PUBLISHED,
            f"{PUBLISHER_PREFIX} flusso gia' pubblicato e uguale al dataset: nessuna scrittura | {self.where}",
        )

    def _read_back(self) -> RowResult:
        """Read the published flow once and compare it with the dataset."""
        response, failure = self.perform(OP_READ_PUBLISHED)
        if failure is not None:
            return self.failed(failure)
        if response.status_code != 200:
            return self.failed(self.unexpected(OP_READ_PUBLISHED, "200", response.status_code))
        body, failure = self.json_object(OP_READ_PUBLISHED, response)
        if failure is not None:
            return self.failed(failure)
        differences, failure = self.compare(body)
        if failure is not None:
            return self.failed(failure)
        if differences:
            header = (
                f"{PUBLISHER_PREFIX} lettura di ritorno diversa dal dataset dopo la pubblicazione | {self.where} "
                f"| operazione={OP_READ_PUBLISHED}"
            )
            return self.failed("\n".join([header] + differences))
        return self.result(
            ACTION_PUBLISHED,
            f"{PUBLISHER_PREFIX} flusso pubblicato e verificato con la lettura di ritorno | {self.where}",
        )


def publish_flow(
    client: Any,
    flow: FlowDefinition,
    identity: PublisherIdentity,
    *,
    perform_action: Optional[PerformAction] = None,
) -> RowResult:
    """Publish ``flow`` on FDR3 idempotently and return the row result.

    Runs the state machine of the module docstring with ``client`` (a
    ``RestClient`` or a compatible fake exposing ``request``).
    ``perform_action`` defaults to the real ``perform_fdr_action``; methods and
    paths always come from the real ``DEFAULT_ENDPOINTS`` (both imported lazily,
    at call time).

    Raises, before any call: TypeError for wrong argument types, ValueError for
    an invalid flow, a serialization error or an endpoint path that cannot be
    resolved strictly, ImportError if ``src.integration.fdr3.utils_fdr`` cannot
    be imported. After the first call it never raises an ``Exception``: every
    failure becomes a ``failed`` result (exceptions recorded by type name only).
    """
    flow = _require_flow(flow)
    identity = _require_identity(identity)
    _validate_flow(flow, identity)
    create_body = serialize_json(build_create_payload(flow, identity)).encode("utf-8")
    payments_body = serialize_json(build_payments_payload(flow)).encode("utf-8")

    from src.integration.fdr3.utils_fdr import DEFAULT_ENDPOINTS

    paths = _resolve_endpoints(
        DEFAULT_ENDPOINTS,
        {
            "psp": identity.psp,
            "organization": identity.organization,
            "flow_name": flow.fdr,
            "revision": _REVISION_TEXT,
        },
    )
    if perform_action is None:
        from src.integration.fdr3.utils_fdr import perform_fdr_action

        perform_action = perform_fdr_action
    return _RowPublication(client, flow, identity, perform_action, paths, create_body, payments_body).run()


__all__ = [
    "PUBLISHER_PREFIX",
    "ABSENT",
    "ACTION_PUBLISHED",
    "ACTION_ALREADY_PUBLISHED",
    "ACTION_PLANNED",
    "ACTION_FAILED",
    "OUTCOME_OK",
    "OUTCOME_KO",
    "OP_READ_PUBLISHED",
    "OP_READ_DRAFT",
    "OP_DELETE_DRAFT",
    "OP_CREATE",
    "OP_ADD_PAYMENTS",
    "OP_PUBLISH",
    "PLANNED_OPERATIONS",
    "PATH_SEGMENT_PATTERN",
    "JSON_CONTENT_TYPE",
    "PUBLISHED_REVISION",
    "PUBLISHED_STATUS",
    "PerformAction",
    "PublisherIdentity",
    "OperationRecord",
    "RowResult",
    "serialize_json",
    "build_create_payload",
    "build_payments_payload",
    "compare_published",
    "publish_flow",
]
