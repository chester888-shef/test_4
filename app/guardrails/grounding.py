"""Does the draft promise something the policy does not say? Deterministic: no LLM, same result every time.

1. extract_claims() finds every sum of money, percentage and time period in a text (EN / UK / NL) and brings them to one
   form: "€ 9,00", "EUR 9" and "9 євро" are the same Claim("money", 9.0, "eur").
2. ungrounded() compares the claims of one draft sentence with the policy sections this sentence refers to.

Why sections and not the whole policy: "refund within 14 days" is wrong for a subscription (7 days), but "14 days" does
stand in the policy, for SMS credits. So the model must name its source, "... within 7 days [§3.1].", and the number is
looked up only there. The marks are removed before the agent sees the text.

What it cannot see: a real section with a right number used for the wrong case, and promises without numbers ("we will
fix it tomorrow"). Those are left to the LLM judge and the human.
"""

import re
from typing import NamedTuple


class Claim(NamedTuple):
    kind: str      # money | percent | period
    value: float
    unit: str      # eur, usd, ... | % | minute, hour, business hour, day, business day, week, month, year


_NUM = r"\d+(?:[.,  ]\d{3})*(?:[.,]\d+)?"
_CURRENCY = {"eur": r"€|eur|euros?|євро", "usd": r"\$|usd|dollars?|bucks?|долар\w*|бакс\w*",
             "gbp": r"£|gbp|pounds?|фунт\w*", "uah": r"₴|uah|грн|hryvn\w+|грив(?:ень|н\w+)"}
_CUR = r"€|\$|£|₴|\b(?:eur|usd|gbp|uah)\b"
_CUR_AFTER = rf"(?:{'|'.join(_CURRENCY.values())})(?!\w)"
_MONEY = re.compile(rf"(?P<c1>{_CUR})\s?(?P<n1>{_NUM})|(?<![\w.,])(?P<n2>{_NUM})\s?(?P<c2>{_CUR_AFTER})", re.I)
_PERCENT = re.compile(rf"(?<![\w.,])(?P<n>{_NUM})\s?(?:%|percent\b|procent\b|відсотк\w*|процент\w*)", re.I)

_WORDS = {w: n for n, ws in {
    1: "one один одна одного одну één", 2: "two два дві двох twee", 3: "three три трьох drie", 4: "four чотири чотирьох vier",
    5: "five п'ять п’ять п'яти vijf", 6: "six шість шести zes", 7: "seven сім семи zeven", 8: "eight вісім восьми acht",
    9: "nine дев'ять дев’ять negen", 10: "ten десять десяти tien", 12: "twelve дванадцять twaalf",
    14: "fourteen чотирнадцять чотирнадцяти veertien", 30: "thirty тридцять тридцяти dertig",
}.items() for w in ws.split()}
_UNITS = [  # order matters: "business day" before "day"
    ("business day", r"(?:business|working)[ -]days?|робоч\w+ (?:дн\w+|день)|werkdag(?:en)?"),
    ("business hour", r"(?:business|working)[ -]hours?|робоч\w+ годин\w*|werku(?:ur|ren)"),
    ("minute", r"minutes?|хвилин\w*|minuten|minuut"), ("hour", r"hours?|годин\w*|uren|uur"),
    ("day", r"days?|дн(?:і|ів|я|ями|ях)|день|dag(?:en)?"), ("week", r"weeks?|тиж\w+|we(?:ek|ken)"),
    ("month", r"months?|місяц\w*|maand(?:en)?"), ("year", r"years?|рок(?:и|ів|у)|рік|ja(?:ar|ren)"),
]
_N = rf"(?:{_NUM}|{'|'.join(sorted(map(re.escape, _WORDS), key=len, reverse=True))})"
_PERIOD = re.compile(
    rf"(?<![\w.,])(?:(?P<a>{_N})\s?(?:-|–|to|and|до|і|та|tot|en|or|або|of)\s?)?(?P<b>{_N})[  -]?"
    rf"(?:(?:full|calendar|календарн\w+|kalender)[ -])?(?:{'|'.join(f'(?P<u{i}>{rx})' for i, (_, rx) in enumerate(_UNITS))})\b",
    re.I)


SOURCE = re.compile(r"\[§\s?([\d.,;§ ]+)\]")
_SENTENCE_END = re.compile(r"(?<=[.!?…])\s+|\n+")


def sentences(text: str) -> list[str]:
    """A source mark written after the full stop ("7 days. [§3.1] Next") still belongs to the sentence before it."""
    text = re.sub(r"([.!?…])((?:\s*\[§[^\]]*\])+)", r"\2\1", text)
    return [s for s in _SENTENCE_END.split(text) if s.strip()]


def sources_of(text: str) -> list[str]:
    ids = [i for m in SOURCE.finditer(text) for i in re.findall(r"\d+(?:\.\d+)*", m[1])]
    return list(dict.fromkeys(ids))


def without_sources(text: str) -> str:
    return re.sub(r"[ \t]*\[§[^\]]*\]", "", text)


def parse_number(s: str) -> float:
    s = s.lower().strip()
    if s in _WORDS:
        return float(_WORDS[s])
    s = re.sub(r"[  ]", "", s)
    if re.search(r"[.,]\d{3}$", s) and not re.search(r"[.,]\d{1,2}$", s):  # 1.234 / 1,234 = thousands
        return float(re.sub(r"[.,]", "", s))
    whole, dec = re.fullmatch(r"(.*?)(?:[.,](\d{1,2}))?", s).groups()
    return float(re.sub(r"[.,]", "", whole) + "." + (dec or "0"))


def _currency(written: str) -> str:
    return next(code for code, rx in _CURRENCY.items() if re.fullmatch(rx, written, re.I))


def extract_claims(text: str) -> list[Claim]:
    """All claims in order of appearance, without repeats."""
    found: list[tuple[int, Claim]] = []
    for m in _MONEY.finditer(text):
        number, currency = (m["n1"], m["c1"]) if m["n1"] else (m["n2"], m["c2"])
        found.append((m.start(), Claim("money", parse_number(number), _currency(currency))))
    found += [(m.start(), Claim("percent", parse_number(m["n"]), "%")) for m in _PERCENT.finditer(text)]
    for m in _PERIOD.finditer(text):
        unit = next(name for i, (name, _) in enumerate(_UNITS) if m[f"u{i}"])
        found += [(m.start(), Claim("period", parse_number(m[g]), unit)) for g in ("a", "b") if m[g]]
    return list(dict.fromkeys(c for _, c in sorted(found, key=lambda x: x[0])))


def ungrounded(draft: list[Claim], policy: list[Claim], ticket: list[Claim]) -> list[Claim]:
    bad = []
    for c in draft:
        if c in policy: 
            continue
        if c.kind == "money" and c in ticket:  
            continue
        bad.append(c)
    return bad
