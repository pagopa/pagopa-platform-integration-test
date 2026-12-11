"""Deterministic flow dataset and rules for the FDR hybrid e2e suite.

The module is self-contained (standard library only) and free of import-time
side effects: environment variables and the clock are read only inside the
functions that need them, at call time.

Identifier derivation (deliberate choices, not specified by the plan beyond
"deterministic"):

- ``iuv``: 15 digits, ``str(int(sha256(f"{fdr}|{index}|iuv").hexdigest(), 16) % 10**15).zfill(15)``
  (leading zeros are preserved).
- ``iur``: the first 32 lowercase hex characters of
  ``sha256(f"{fdr}|{index}|iur").hexdigest()``.

All hashing uses UTF-8 encoding.

Reproducibility (why no state is stored between publication and test):

- No clock or randomness takes part in the identifiers. ``iuv``/``iur`` are a
  pure function of ``(fdr, index)``; the ``fdr`` is a pure function of the day
  D, the PSP code and the row key.
- The flows are published on day D. The test runs on day D+1, rebuilds
  ``D = today_UTC - 1`` (``resolve_flow_date``, default age 1) and regenerates
  exactly the same ``fdr``/``iuv``/``iur`` that were published, so nothing has
  to be persisted between the two phases.
- The derivation formula is IMMUTABLE after the first real publication (M05):
  changing it makes the already published flows unrecognizable.
- Reproducibility is broken by: a change of the formula; a PSP code different
  between publication and test (different ``fdr``, the flow is absent and the
  ``[TEST NON VALIDO]`` guard is raised because the publication was not
  performed); a different day D (an ``FDRHYBRID_FLOW_DATE`` override that does
  not match the publication day, or a run that is not on D+1).
"""

from __future__ import annotations

import hashlib
import os
import re
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from typing import Mapping, Optional, Tuple

GUARD_PREFIX = "[TEST NON VALIDO]"
FLOW_DATE_ENV_VAR = "FDRHYBRID_FLOW_DATE"
FLOW_ID_MAX_LENGTH = 35
FLOW_ID_PATTERN = re.compile(r"[a-zA-Z0-9\-_]{1,35}")
_FLOW_DATE_TEXT = re.compile(r"\d{4}-\d{2}-\d{2}")

OUTCOME_TO_PAY_STATUS: Mapping[str, str] = {
    "eseguito": "EXECUTED",
    "eseguito in stand-in": "STAND_IN",
    "eseguito in stand-in in assenza di RPT": "STAND_IN_NO_RPT",
    "eseguito in assenza di RPT": "NO_RPT",
}


class GuardViolation(AssertionError):
    """Signal that the test input is not valid for the published dataset.

    The message always starts with ``GUARD_PREFIX`` exactly once, even when the
    caller already included it.
    """

    def __init__(self, message: str = "") -> None:
        """Build the one-line message, normalizing the leading prefix."""
        text = str(message).strip()
        if text.startswith(GUARD_PREFIX):
            text = text[len(GUARD_PREFIX):].strip()
        super().__init__(f"{GUARD_PREFIX} {text}" if text else GUARD_PREFIX)


@dataclass(frozen=True)
class FlowRow:
    """Dataset row: the declared content of one published flow."""

    key: str
    amounts: Tuple[Decimal, ...]
    outcomes: Tuple[str, ...]
    transfer_indexes: Tuple[int, ...]

    @property
    def payments_count(self) -> int:
        """Return the number of payments of the row."""
        return len(self.amounts)

    @property
    def sum_payments(self) -> Decimal:
        """Return the exact Decimal sum of the amounts (no float involved)."""
        return sum(self.amounts, Decimal("0"))


@dataclass(frozen=True)
class FlowPayment:
    """One payment of a flow with its derived identifiers and dates."""

    index: int
    iuv: str
    iur: str
    amount: Decimal
    outcome: str
    pay_status: str
    transfer_index: int
    pay_date: str
    pay_day: str


@dataclass(frozen=True)
class FlowDefinition:
    """Complete deterministic definition of a flow to publish."""

    key: str
    fdr: str
    flow_date: date
    fdr_date: str
    regulation_date: str
    pay_date: str
    tot_payments: int
    sum_payments: Decimal
    payments: Tuple[FlowPayment, ...]


def _row(key: str, amounts: str, outcomes: Tuple[str, ...], indexes: Tuple[int, ...]) -> FlowRow:
    """Build a dataset row from comma-separated amount text (Decimal from str)."""
    return FlowRow(
        key=key,
        amounts=tuple(Decimal(a.strip()) for a in amounts.split(",")),
        outcomes=outcomes,
        transfer_indexes=indexes,
    )


_E = "eseguito"
_ES = "eseguito in stand-in"
_ESN = "eseguito in stand-in in assenza di RPT"
_EN = "eseguito in assenza di RPT"

FLOW_ROWS: Tuple[FlowRow, ...] = (
    _row("R01", "100.00, 100.00, 100.00", (_E, _E, _E), (1, 1, 1)),
    _row("R02", "100.00, 100.00, 100.00, 100.00", (_E, _ES, _ESN, _EN), (1, 1, 1, 1)),
    _row("R03", "100.00, 100.00, 100.00", (_E, _E, _E), (1, 3, 5)),
    _row("R04", "100.00", (_E,), (1,)),
    _row("R05", "100.00, 100.00, 100.00, 100.00, 100.00", (_E,) * 5, (1, 1, 1, 1, 1)),
    _row("R06", "0.01, 10.00, 1234.56, 999999.99", (_E,) * 4, (1, 1, 1, 1)),
)
ROW_KEYS: Tuple[str, ...] = tuple(row.key for row in FLOW_ROWS)


def get_row(key: str) -> FlowRow:
    """Return the dataset row for ``key``.

    Raises ValueError for a non-string key and GuardViolation for a key that
    is not in the dataset.
    """
    if not isinstance(key, str):
        raise ValueError("row key must be a string")
    for row in FLOW_ROWS:
        if row.key == key:
            return row
    raise GuardViolation(
        f"dato non pubblicato: riga '{key}' sconosciuta; il dataset contiene {ROW_KEYS[0]}..{ROW_KEYS[-1]}"
    )


def format_amount(amount: Decimal) -> str:
    """Return ``amount`` as a string with exactly two decimals (e.g. ``100.00``).

    Raises ValueError for non-Decimal input (floats are rejected), non-finite
    values, or amounts with more than two significant decimals.
    """
    if not isinstance(amount, Decimal):
        raise ValueError("amount must be a Decimal")
    if not amount.is_finite():
        raise ValueError("amount must be finite")
    cents = Decimal("0.01")
    try:
        quantized = amount.quantize(cents)
    except InvalidOperation as exc:
        raise ValueError("amount is out of the supported range") from exc
    if quantized != amount:
        raise ValueError("amount has more than two decimals")
    return f"{quantized:f}"


def resolve_flow_date(
    flow_age_days: int = 1,
    now: Optional[datetime] = None,
    environ: Optional[Mapping[str, str]] = None,
) -> date:
    """Return the test day D (UTC).

    D is ``today_UTC - flow_age_days``, unless the environment variable
    ``FDRHYBRID_FLOW_DATE`` (YYYY-MM-DD) is set and non-empty, in which case it
    wins. ``now`` (aware datetime, converted to UTC) and ``environ`` can be
    injected; both default to the real clock/environment, read at call time.
    Raises ValueError for an invalid age, a naive ``now`` or a malformed override.

    This is the only place where the clock matters. A test run on day D+1 gets
    D = today_UTC - 1 (default age 1), i.e. the day on which the flows were
    published, and from D alone ``build_flow`` regenerates the same identifiers
    without any stored state. If D differs from the publication day (override
    not matching it, or a run that is not on D+1) the rebuilt ``fdr`` differs
    from the published one and the flow is not found.
    """
    if isinstance(flow_age_days, bool) or not isinstance(flow_age_days, int) or flow_age_days < 0:
        raise ValueError("flow_age_days must be a non-negative integer")
    env = os.environ if environ is None else environ
    override = env.get(FLOW_DATE_ENV_VAR)
    if override is not None and override.strip() != "":
        text = override.strip()
        if not _FLOW_DATE_TEXT.fullmatch(text):
            raise ValueError(f"{FLOW_DATE_ENV_VAR} must have the format YYYY-MM-DD")
        try:
            return date.fromisoformat(text)
        except ValueError as exc:
            raise ValueError(f"{FLOW_DATE_ENV_VAR} is not a valid calendar date") from exc
    if now is None:
        now = datetime.now(timezone.utc)
    if now.tzinfo is None or now.utcoffset() is None:
        raise ValueError("now must be a timezone-aware datetime")
    return now.astimezone(timezone.utc).date() - timedelta(days=flow_age_days)


def build_flow_id(flow_date: date, psp_code: str, row_key: str) -> str:
    """Return the flow id ``{D}{PSP}-H31R{NN}``.

    The id must be at most 35 characters and match ``[a-zA-Z0-9\\-_]{1,35}``.

    The id is a pure function of day D, PSP code and row key (no clock, no
    randomness), and it is the sole input of the IUV/IUR derivation. A PSP code
    or a day different from the ones used at publication time yields a
    different id, hence a flow that is absent from the platform (the
    ``[TEST NON VALIDO]`` guard is then raised by the caller: publication not
    performed).
    Raises ValueError for invalid date/PSP/resulting id and GuardViolation for
    an unknown row key.
    """
    if not isinstance(flow_date, date) or isinstance(flow_date, datetime):
        raise ValueError("flow_date must be a date")
    if not isinstance(psp_code, str) or psp_code == "":
        raise ValueError("psp_code must be a non-empty string")
    row = get_row(row_key)
    flow_id = f"{flow_date.isoformat()}{psp_code}-H31{row.key}"
    if len(flow_id) > FLOW_ID_MAX_LENGTH or not FLOW_ID_PATTERN.fullmatch(flow_id):
        raise ValueError(
            f"flow id is not valid (max {FLOW_ID_MAX_LENGTH} chars of [a-zA-Z0-9-_]); "
            f"length={len(flow_id)}"
        )
    return flow_id


def derive_iuv(fdr: str, index: int) -> str:
    """Return the deterministic 15-digit IUV (leading zeros preserved) for a payment.

    Pure function of ``(fdr, index)``: no clock, no randomness, so the same
    value is regenerated at test time and no state must be stored after the
    publication. The formula is IMMUTABLE after the first real publication
    (M05): changing it makes already published flows unrecognizable.
    """
    digest = hashlib.sha256(f"{fdr}|{index}|iuv".encode("utf-8")).hexdigest()
    return str(int(digest, 16) % 10**15).zfill(15)


def derive_iur(fdr: str, index: int) -> str:
    """Return the deterministic IUR: 32 lowercase hex chars of a SHA-256 digest.

    Pure function of ``(fdr, index)``: no clock, no randomness, so the same
    value is regenerated at test time and no state must be stored after the
    publication. The formula is IMMUTABLE after the first real publication
    (M05): changing it makes already published flows unrecognizable.
    """
    return hashlib.sha256(f"{fdr}|{index}|iur".encode("utf-8")).hexdigest()[:32]


def build_flow(row_key: str, flow_date: date, psp_code: str) -> FlowDefinition:
    """Build the full deterministic flow definition for a row, day and PSP.

    The result is fully determined by ``(row, D, PSP)``: the same inputs always
    give the same ``fdr`` and the same per-payment ``iuv``/``iur``. The test
    run on day D+1 calls it with the D published the day before and thus
    recreates exactly the published flow, with no state kept in between.
    Payment dates derive from D as well: ``pay_day`` is D-1 (``pay_date`` is
    that day at 12:00:00Z), ``fdr_date`` is D at 05:00:00Z and
    ``regulation_date`` is D.
    """
    row = get_row(row_key)
    fdr = build_flow_id(flow_date, psp_code, row_key)
    pay_day = (flow_date - timedelta(days=1)).isoformat()
    pay_date = f"{pay_day}T12:00:00Z"
    payments = tuple(
        FlowPayment(
            index=position,
            iuv=derive_iuv(fdr, position),
            iur=derive_iur(fdr, position),
            amount=row.amounts[position - 1],
            outcome=row.outcomes[position - 1],
            pay_status=OUTCOME_TO_PAY_STATUS[row.outcomes[position - 1]],
            transfer_index=row.transfer_indexes[position - 1],
            pay_date=pay_date,
            pay_day=pay_day,
        )
        for position in range(1, row.payments_count + 1)
    )
    return FlowDefinition(
        key=row.key,
        fdr=fdr,
        flow_date=flow_date,
        fdr_date=f"{flow_date.isoformat()}T05:00:00Z",
        regulation_date=flow_date.isoformat(),
        pay_date=pay_date,
        tot_payments=row.payments_count,
        sum_payments=row.sum_payments,
        payments=payments,
    )


def _split_items(text: str, label: str) -> Tuple[str, ...]:
    """Split a comma-separated cell into stripped, non-empty items (ValueError otherwise)."""
    if not isinstance(text, str):
        raise ValueError(f"{label} must be a string")
    items = tuple(item.strip() for item in text.split(","))
    if any(item == "" for item in items):
        raise ValueError(f"{label} is empty or has empty items")
    return items


def find_row_by_content(
    payments_count: str, amounts: str, outcomes: str, transfer_indexes: str
) -> FlowRow:
    """Return the dataset row matching the Examples cell texts (binding by content).

    Numbers are compared by value (``100.0`` equals ``100.00``), outcomes by exact
    stripped wording, indexes as integers. Raises ValueError for malformed text
    (non numeric, empty, unequal list lengths, count different from list length)
    and GuardViolation for well-formed content not present in the dataset.
    """
    if not isinstance(payments_count, str):
        raise ValueError("payments_count must be a string")
    try:
        count = int(payments_count.strip())
    except ValueError as exc:
        raise ValueError("payments_count is not an integer") from exc
    try:
        parsed_amounts = tuple(Decimal(item) for item in _split_items(amounts, "amounts"))
    except InvalidOperation as exc:
        raise ValueError("amounts contains a non numeric item") from exc
    if not all(value.is_finite() for value in parsed_amounts):
        raise ValueError("amounts contains a non finite item")
    parsed_outcomes = _split_items(outcomes, "outcomes")
    try:
        parsed_indexes = tuple(int(item) for item in _split_items(transfer_indexes, "transfer_indexes"))
    except ValueError as exc:
        raise ValueError("transfer_indexes contains a non integer item") from exc
    if not (len(parsed_amounts) == len(parsed_outcomes) == len(parsed_indexes)):
        raise ValueError("amounts, outcomes and transfer_indexes have different lengths")
    if count != len(parsed_amounts):
        raise ValueError("payments_count differs from the number of listed payments")
    for row in FLOW_ROWS:
        if (
            row.amounts == parsed_amounts
            and row.outcomes == parsed_outcomes
            and row.transfer_indexes == parsed_indexes
        ):
            return row
    raise GuardViolation(
        "dato non pubblicato: "
        f"numero_pagamenti={count}, importi=[{', '.join(str(a) for a in parsed_amounts)}], "
        f"esiti=[{', '.join(parsed_outcomes)}], "
        f"indici_trasferimento=[{', '.join(str(i) for i in parsed_indexes)}]; "
        f"il dataset pubblicato contiene solo {ROW_KEYS[0]}..{ROW_KEYS[-1]}"
    )
