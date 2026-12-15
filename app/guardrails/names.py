"""Local person-name detection (EN / UK / NL): no model, no network.

An external LLM would find names better, but sending it the text IS the leak we want to prevent.
Evidence used, strongest first:
  1. position: the line after a closing ("Best regards,"), "From: ...", "my name is ...", "owner is ..."
  2. a public first-name list (first_names.txt, from Faker) followed by a capitalised surname
  3. a full name found once is hidden everywhere in the text, also its parts ("Anna Smit" → later "Anna")
Known limits: lower-case names, rare first names without any context, inflected Ukrainian forms ("Ірині").
"""

import re
from pathlib import Path

_W = r"[A-ZÀ-ÖØ-ÞА-ЯІЇЄҐ][a-zß-öø-ÿа-яіїєґ'’]+(?:-[A-ZÀ-ÖØ-ÞА-ЯІЇЄҐ][a-zß-öø-ÿа-яіїєґ'’]+)?"
_PARTICLE = r"(?:van der|van den|van de|van|de|den|der|von|di|da)"
_FULL = rf"{_W}(?: {_PARTICLE})?(?: {_W}){{1,2}}"
_ANY = rf"{_W}(?:(?: {_PARTICLE})?(?: {_W}){{1,2}})?"  # also a single first name

_CLOSING = (r"(?:best regards|kind regards|warm regards|regards|many thanks|thanks|thank you|cheers|best wishes|best"
            r"|sincerely|yours sincerely|yours faithfully"
            r"|з повагою|з найкращими побажаннями|щиро ваш|щиро ваша|дякую|гарного дня"
            r"|met vriendelijke groet(?:en)?|vriendelijke groet(?:en)?|hartelijke groet(?:en)?|groetjes|groeten|groet|mvg"
            r"|alvast bedankt|bedankt alvast|bedankt)")
_POSITION = [
    # closing on its own line, the name alone on the next non-empty line
    re.compile(rf"(?:^|\n)[> \t]*(?i:{_CLOSING})[,.!]?[ \t]*\n[>\s]*(?P<n>{_ANY})[ \t]*(?=\n|$)"),
    # "Best, Daniel Carter" at the end of a line
    re.compile(rf"\b(?i:{_CLOSING}),[ \t]+(?P<n>{_ANY})[ \t]*(?=\n|$)"),
    # mail headers, also inside forwards and quotes
    re.compile(rf"(?:^|\n)[> \t]*(?i:from|van|від|to|aan|кому|cc):[ \t]*\"?(?P<n>{_FULL})"),
    re.compile(rf"(?i:\bon\b)[^\n]{{6,30}},[ \t](?P<n>{_ANY})[ \t]*(?:\([^)\n]*\)[ \t]*)?wrote:"),
    re.compile(rf"\bschreef[ \t](?P<n>{_ANY})[ \t]*(?:\([^)\n]*\))?[ \t]*:"),
    re.compile(rf"\d{{2}}:\d{{2}},?[ \t](?P<n>{_ANY})[ \t]*(?:\([^)\n]*\)[ \t]*)?пише:"),
    # introductions
    re.compile(rf"(?i:\bmy name is|\bmijn naam is|\bik heet|\bмене звати|\bмоє ім['’]я)[ \t]+(?P<n>{_ANY})"),
    # "workspace owner: X Y", "the new IT admin, X Y", "ten name van X Y", "Отримувач: X Y"
    re.compile(rf"(?i:\bowner|\badmin|\badministrator|\bmanager|\bcontact(?: person)?|\brecipient|\baccount holder"
               rf"|\bten name van|\bt\.n\.v\.|\bcontactpersoon|\beigenaar|\bbeheerder"
               rf"|\bотримувач|\bвласник|\bвласниця|\bконтактна особа)(?:[:,]| is| ist)?[ \t]+(?P<n>{_FULL})"),
]
# lookahead = overlapping search: in "Yesterday Charlotte Baker" the pair must also be tried from "Charlotte"
_PAIR = re.compile(rf"\b(?=(?P<n>(?P<first>{_W})(?: {_PARTICLE})?(?: {_W}){{1,2}})\b)")
_GREETING = re.compile(rf"(?:^|\n)[> \t]*(?i:hi|hello|hey|dear|hallo|hoi|beste|dag|привіт|вітаю|доброго дня)[ ,]+(?P<n>{_W})\b")

# Capitalised words that are never part of a person's name here: our brand, roles, months, generic mail words.
_STOP = {w.lower() for w in (
    "Tasklane Support Team Customer Service Sales Office Manager Project Lead Head Finance Founder Administrator "
    "Operations Security Success Engineering Billing Starter Business Enterprise Plan Workspace Order Invoice Sent "
    "January February March April June July August September October November December Monday Tuesday Wednesday "
    "Thursday Friday Saturday Sunday Slack Google Microsoft Teams GitHub Jira Windows Android Samsung Galaxy Chrome "
    "Road Street Lane Grove Avenue The This That Please Hello Dear Надіслано Verstuurd Команда Підтримка").split()}

FIRST_NAMES = frozenset(
    line.strip().lower() for line in Path(__file__).with_name("first_names.txt").read_text(encoding="utf-8").splitlines()
    if line.strip() and not line.startswith("#"))


def _allowed(name: str) -> bool:
    return not any(w.lower() in _STOP for w in name.split())


def find_names(text: str) -> list[tuple[int, int]]:
    """Return (start, end) of person names; overlaps are resolved by the caller (first wins)."""
    found: list[tuple[int, int]] = []
    for rx in _POSITION:
        found += [m.span("n") for m in rx.finditer(text) if _allowed(m["n"])]
    for m in _PAIR.finditer(text):
        if m["first"].lower() not in FIRST_NAMES:
            continue
        name = m["n"]
        while len(name.split()) > 1 and not _allowed(name):  # "Anna Smit Support" → "Anna Smit"
            name = name.rsplit(" ", 1)[0]
        if len(name.split()) > 1:
            found.append((m.start("n"), m.start("n") + len(name)))
    found += [m.span("n") for m in _GREETING.finditer(text) if m["n"].lower() in FIRST_NAMES]

    known: set[str] = set()
    for s, e in found:
        name = text[s:e]
        known.add(name)
        parts = [w for w in name.split() if w[0].isupper() and len(w) >= 3]
        known.update(parts if len(parts) > 1 else [])
    for name in sorted(known, key=len, reverse=True):
        found += [m.span() for m in re.finditer(rf"(?<!\w){re.escape(name)}(?!\w)", text)]
    # longest first, so "Anna Smit" wins over "Anna" at the same place
    return sorted(set(found), key=lambda x: (x[0] - x[1], x[0]))
