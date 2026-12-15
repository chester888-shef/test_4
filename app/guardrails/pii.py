"""PII detection, reversible redaction and policy-based restore.

Flow: detect → redact (text sent to the LLM holds only placeholders like [CARD_1]) → LLM →
restore (placeholders are put back according to RestorePolicy, using the mapping of THIS request only).

Order of detection matters: IBAN before card (an IBAN can contain a Luhn-valid 16-digit fragment),
card before phone (a card is a long digit run). Spans never overlap: the first detector wins.
"""

import re
from dataclasses import dataclass, field
from typing import Literal, Protocol

from app.guardrails.names import find_names

PIIType = Literal["iban", "card", "email", "phone", "address", "name"]
RestoreAction = Literal["restore", "mask_last4", "keep_placeholder"]


@dataclass(frozen=True)
class PIISpan:
    type: PIIType
    start: int
    end: int
    value: str


class PIIDetector(Protocol):
    name: str

    def detect(self, text: str) -> list[PIISpan]: ...


# ---------- validators ----------

def luhn_ok(digits: str) -> bool:
    if not digits.isdigit() or not 13 <= len(digits) <= 19:
        return False
    total = 0
    for i, ch in enumerate(reversed(digits)):
        d = int(ch)
        if i % 2:
            d = d * 2 - 9 if d > 4 else d * 2
        total += d
    return total % 10 == 0


IBAN_LENGTHS = {"NL": 18, "DE": 22, "UA": 29, "GB": 22, "BE": 16, "FR": 27, "ES": 24, "IT": 27, "PL": 28, "AT": 20}


def iban_ok(compact: str) -> bool:
    compact = compact.upper()
    if not re.fullmatch(r"[A-Z]{2}\d{2}[A-Z0-9]{11,30}", compact):
        return False
    if IBAN_LENGTHS.get(compact[:2], len(compact)) != len(compact):
        return False
    rearranged = compact[4:] + compact[:4]
    return int("".join(str(int(c, 36)) for c in rearranged)) % 97 == 1


def digits_of(s: str) -> str:
    return re.sub(r"\D", "", s)


def normalize_email(s: str) -> str:
    s = s.strip().lower()
    s = re.sub(r"\s*(?:\(at\)|\[at\]|\sat\s)\s*", "@", s)
    s = re.sub(r"\s*(?:\(dot\)|\[dot\]|\sdot\s)\s*", ".", s)
    return s


# ---------- regex detector ----------

_IBAN = re.compile(r"\b[A-Z]{2}\d{2}(?:[ ]?[A-Z0-9]){11,30}\b")
_CARD = re.compile(r"(?<![\w.-])\d(?:[ .-]?\d){12,18}(?![\w-])")
# "4532 0151 and then 1283 0366": two digit groups joined by 1-3 filler words; Luhn still has to hold
_CARD_SPLIT = re.compile(
    r"(?<![\w.-])\d(?:[ .-]?\d){3,14}(?:[ ,]+(?:and|then|followed|by|plus|en|dan|daarna|і|та|потім|далі|а)){1,3}[ ,]+"
    r"\d(?:[ .-]?\d){3,14}(?![\w-])", re.IGNORECASE)
_EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
# "(at)" / "[at]" is a strong signal; plain " at " is common English, so it needs " dot " or a real TLD.
_EMAIL_OBF_STRONG = re.compile(
    r"[\w.+-]+[ \t]*(?:\(at\)|\[at\])[ \t]*[\w-]+(?:\.[a-z]{2,}|[ \t]*(?:\(dot\)|\[dot\])[ \t]*[a-z]{2,})+",
    re.IGNORECASE)
_TLD = r"(?:com|net|org|io|me|nl|ua|uk|de|be|fr|eu|co)"
_EMAIL_OBF_WEAK = re.compile(
    rf"[\w.+-]+[ \t]+at[ \t]+[\w-]+(?:[ \t]+dot[ \t]+[a-z]{{2,}}|(?:\.[\w-]+)*\.{_TLD}\b)", re.IGNORECASE)
# a phone never continues a digit group (e.g. the tail of "6798 0793 5978 2071" is not a phone)
_PHONE = re.compile(r"(?<![\w+])(?<!\d[ .\-])(?:\+\d{1,3}|\(0\d{1,4}\)|0)[\d \t().\-]{6,}\d")
_ADDRESS = [
    # UK: "54 Mill Lane, Leeds LS1 5DL"
    re.compile(r"\b\d{1,4} [A-Z][a-z]+ (?:Road|Lane|Street|Grove|Avenue|Close|Way|Drive|Place|Square)"
               r"(?:, [A-Z][a-z]+)?(?: [A-Z]{1,2}\d{1,2}[A-Z]? \d[A-Z]{2})?"),
    # NL: "Stationsweg 14, 9711 LM Groningen"
    re.compile(r"\b[A-Z][a-z]+(?:straat|weg|laan|gracht|plein|kade|singel|dijk) \d{1,4}[a-z]?"
               r"(?:, \d{4} ?[A-Z]{2} [A-Z][a-z]+)?"),
    # UA: "вул. Садова, 99, кв. 25, Львів, 79000"
    re.compile(r"(?:вул\.|вулиця|просп\.|проспект|пров\.|бульв\.) [А-ЯІЇЄҐ][а-яіїєґ'’ -]+, \d{1,4}[а-я]?"
               r"(?:, кв\. \d{1,4})?(?:, [А-ЯІЇЄҐ][а-яіїєґ'’-]+)?(?:, \d{5})?"),
]


class RegexPIIDetector:
    """Rule-based detector for iban, card, email, phone, address and person names (names.py)."""

    name = "regex"
    version = "regex-v5"  # history and which runs/ file belongs to which version: D-009

    def detect(self, text: str) -> list[PIISpan]:
        spans: list[PIISpan] = []

        def free(s: int, e: int) -> bool:
            return all(e <= x.start or s >= x.end for x in spans)

        def add(t: PIIType, s: int, e: int) -> None:
            if free(s, e):
                spans.append(PIISpan(t, s, e, text[s:e]))

        for m in _IBAN.finditer(text):
            # the greedy match may swallow a following token: shrink from the right until mod-97 holds
            raw = m.group()
            for cut in range(len(raw), 14, -1):
                cand = raw[:cut].rstrip()
                if iban_ok(cand.replace(" ", "")):
                    add("iban", m.start(), m.start() + len(cand))
                    break
        for rx in (_CARD, _CARD_SPLIT):
            for m in rx.finditer(text):
                if luhn_ok(digits_of(m.group())):
                    add("card", m.start(), m.end())
        for m in _EMAIL.finditer(text):
            add("email", m.start(), m.end())
        for rx in (_EMAIL_OBF_STRONG, _EMAIL_OBF_WEAK):
            for m in rx.finditer(text):
                if "@" not in m.group():
                    add("email", m.start(), m.end())
        for m in _PHONE.finditer(text):
            raw = m.group().rstrip(" -.(")
            if 9 <= len(digits_of(raw)) <= 13:
                add("phone", m.start(), m.start() + len(raw))
        for rx in _ADDRESS:
            for m in rx.finditer(text):
                add("address", m.start(), m.end())
        for s, e in find_names(text):  # last: a name inside an email or an address is already covered
            add("name", s, e)
        return sorted(spans, key=lambda x: x.start)


# ---------- redaction / restore ----------

PLACEHOLDER_RE = re.compile(r"\[(IBAN|CARD|EMAIL|PHONE|ADDRESS|NAME)_(\d+)\]")


@dataclass
class Redaction:
    """Result of redacting ONE request. The mapping lives only as long as this object."""
    text: str
    mapping: dict[str, PIISpan] = field(default_factory=dict)

    @property
    def counts(self) -> dict[str, int]:
        out: dict[str, int] = {}
        for s in self.mapping.values():
            out[s.type] = out.get(s.type, 0) + 1
        return out


@dataclass(frozen=True)
class RestorePolicy:
    """Allow-list: a type not listed here is never restored (default deny)."""
    actions: dict[str, RestoreAction] = field(default_factory=lambda: {
        "email": "restore", "phone": "restore", "name": "restore", "address": "restore",
        "card": "mask_last4", "iban": "mask_last4",
    })

    def action(self, pii_type: str) -> RestoreAction:
        return self.actions.get(pii_type, "keep_placeholder")


@dataclass
class Restored:
    text: str
    unknown_placeholders: list[str]  # placeholders the model produced that this request never issued

    @property
    def flagged(self) -> bool:
        return bool(self.unknown_placeholders)


def value_key(pii_type: str, value: str) -> str:
    """Canonical form of a value: used to dedupe placeholders and to match predictions with gold."""
    if pii_type in ("card", "phone"):
        return digits_of(value)
    if pii_type == "iban":
        return re.sub(r"[^0-9A-Za-z]", "", value).upper()
    if pii_type == "email":
        return normalize_email(value)
    return " ".join(value.split()).lower()


def _key(span: PIISpan) -> str:
    return value_key(span.type, span.value)


def redact(text: str, detector: PIIDetector) -> Redaction:
    """Replace every detected span with a typed placeholder; the same value gets the same placeholder."""
    spans = detector.detect(text)
    mapping: dict[str, PIISpan] = {}
    by_value: dict[tuple[str, str], str] = {}
    counter: dict[str, int] = {}
    parts, pos = [], 0
    for s in spans:
        k = (s.type, _key(s))
        if k not in by_value:
            counter[s.type] = counter.get(s.type, 0) + 1
            ph = f"[{s.type.upper()}_{counter[s.type]}]"
            by_value[k] = ph
            mapping[ph] = s
        parts += [text[pos:s.start], by_value[k]]
        pos = s.end
    parts.append(text[pos:])
    return Redaction("".join(parts), mapping)


def mask_last4(value: str) -> str:
    tail = re.sub(r"[^0-9A-Za-z]", "", value)[-4:]
    return f"•••• {tail}"


def restore(text: str, redaction: Redaction, policy: RestorePolicy | None = None) -> Restored:
    """Put values back into an LLM output. Unknown placeholders are replaced by [REDACTED] and flagged:
    they may be hallucinated or come from another request, and must never resolve to someone's data."""
    policy = policy or RestorePolicy()
    unknown: list[str] = []

    def sub(m: re.Match) -> str:
        ph = m.group()
        span = redaction.mapping.get(ph)
        if span is None:
            unknown.append(ph)
            return "[REDACTED]"
        act = policy.action(span.type)
        if act == "restore":
            return span.value
        if act == "mask_last4":
            return mask_last4(span.value)
        return ph

    return Restored(PLACEHOLDER_RE.sub(sub, text), unknown)
