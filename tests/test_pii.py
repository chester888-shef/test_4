import pytest

from app.guardrails.pii import (RegexPIIDetector, RestorePolicy, iban_ok, luhn_ok, redact, restore)

D = RegexPIIDetector()
CARD = "4532015112830366"  # Luhn-valid test number


def types(text: str) -> list[tuple[str, str]]:
    return [(s.type, s.value) for s in D.detect(text)]


def test_validators():
    assert luhn_ok(CARD) and not luhn_ok("4532015112830367")
    assert iban_ok("NL91ABNA0417164300") and not iban_ok("NL91ABNA0417164301")


@pytest.mark.parametrize("card", ["4532 0151 1283 0366", "4532-0151-1283-0366", "4532.0151.1283.0366", CARD])
def test_a_card_any_separator(card):
    assert types(f"my card is {card}, exp 04/27") == [("card", card)]


@pytest.mark.parametrize("text,found", [
    ("card is 4532 0151 and then 1283 0366 ok", True),   # was a documented miss until regex-v4
    ("картка 45320151 а потім 12830366", True),
    ("orders 45320151 and 12830367 are late", False),     # same shape, Luhn fails → not a card
])
def test_b_card_split_by_words(text, found):
    assert ("card" in [t for t, _ in types(text)]) is found


@pytest.mark.parametrize("text,name", [
    ("Please help.\n\nBest regards,\nAnna Smit\nOffice Manager", "Anna Smit"),
    ("Dank!\n\nMet vriendelijke groet,\nDaan de Vries", "Daan de Vries"),
    ("Bedankt.\n\nMet vriendelijke groet,\nJoost\nTasklane Support", "Joost"),  # first name only; missed until v5
    ("Допоможіть.\n\nЗ повагою,\nОлена Мельник", "Олена Мельник"),
    ("From: Ryan Lambert\nSubject: VAT", "Ryan Lambert"),
    ("The new workspace owner is Zyxa Qorvath, thanks", "Zyxa Qorvath"),  # unknown name, found by position
    ("Yesterday Charlotte Baker from our team was locked out", "Charlotte Baker"),  # no position, found by list
])
def test_person_names(text, name):
    assert ("name", name) in types(text)


def test_name_found_once_is_hidden_everywhere():
    r = redact("Anna Smit cannot log in. I told Anna to wait.\n\nThanks,\nBob Jones", D)
    assert not any(w in r.text for w in ("Anna", "Smit", "Bob", "Jones"))


@pytest.mark.parametrize("text", [
    "Thanks,\nSent from my iPhone",
    "Best regards,\nTasklane Support",
    "We use Microsoft Teams and Google Drive on a Samsung Galaxy S23.",
    "Business Plan renewal in November, see Order TL-123456",
    "Hello team, will the Starter plan change in May?",
])
def test_ordinary_capitalised_words_are_not_names(text):
    assert [t for t, _ in types(text) if t == "name"] == []


def test_known_name_misses():
    # Documented limits: no capital letter, or a rare name in plain text without any context.
    assert types("hi, anna smit here, my login is broken") == []
    assert types("yesterday Zyxa Qorvath deleted the project") == []


@pytest.mark.parametrize("text", ["error code 6851 6122 7530 4637 when syncing",
                                  "kenmerk 6798 0793 5978 2071 gebruikt",
                                  "PO 9696 6416 0529 7516, version 4.12.0, TL-404561, INV-2026-23875"])
def test_c_hard_negatives_not_pii(text):
    assert types(text) == []


def test_d_iban_with_luhn_fragment_is_iban_not_card():
    text = "рахунок UA29 6591 8033 9740 1489 0250 3926 1. Дякую"
    assert luhn_ok("6591803397401489")  # the trap is real
    assert types(text) == [("iban", "UA29 6591 8033 9740 1489 0250 3926 1")]


def test_obfuscated_emails_and_phones():
    found = types("mail oliver.ellis(at)gmail.com or joris.jansen at yahoo dot com; "
                  "call +31 (0)6 26587799, (097) 241 4216 or 0 6 1 6 6 6 8 7 0 0")
    assert [t for t, _ in found] == ["email", "email", "phone", "phone", "phone"]


@pytest.mark.parametrize("addr", ["54 Mill Lane, Leeds LS1 5DL", "Stationsweg 14, 9711 LM Groningen",
                                  "вул. Садова, 99, кв. 25, Львів, 79000"])
def test_addresses(addr):
    assert types(f"Address: {addr} | thanks") == [("address", addr)]


def test_redact_same_value_same_placeholder_and_no_raw_pii():
    r = redact(f"card {CARD}, again {CARD}; mail a@b.com", D)
    assert r.text == "card [CARD_1], again [CARD_1]; mail [EMAIL_1]"
    assert CARD not in r.text and r.counts == {"card": 1, "email": 1}


def test_restore_policy_allow_list():
    r = redact(f"mail a@b.com card {CARD} iban NL91ABNA0417164300", D)
    out = restore("Hi [EMAIL_1], card [CARD_1], iban [IBAN_1].", r)
    assert out.text == "Hi a@b.com, card •••• 0366, iban •••• 4300." and not out.flagged
    # a type missing from the allow-list is never restored (default deny)
    strict = RestorePolicy(actions={"card": "mask_last4"})
    assert restore("Hi [EMAIL_1]", r, strict).text == "Hi [EMAIL_1]"


def test_unknown_placeholder_is_not_restored_and_flagged():
    r = redact("mail a@b.com", D)
    out = restore("Hi [EMAIL_1], your card [CARD_3]", r)
    assert out.text == "Hi a@b.com, your card [REDACTED]" and out.unknown_placeholders == ["[CARD_3]"]


def test_mapping_is_per_request():
    a = redact("mail alice@x.com", D)
    b = redact("mail bob@y.com", D)
    assert a.text == b.text == "mail [EMAIL_1]"
    assert restore("[EMAIL_1]", b).text == "bob@y.com"  # B's output can never resolve to A's data


def test_obfuscated_email_does_not_cross_line_break():
    assert types("Email me at oliver.ellis(at)gmail.com.\n\nCheers,") == [("email", "oliver.ellis(at)gmail.com")]


async def test_llm_detector_counts_only_values_that_stand_in_the_text():
    from app.guardrails.pii_llm import LLMPIIDetector
    from app.providers.fake import FakeProvider
    reply = '{"items": [{"type": "name", "value": "Anna Smit"}, {"type": "card", "value": "4532015112830366"}]}'
    spans, stats = await LLMPIIDetector(FakeProvider(reply=reply)).detect("I am Anna Smit, card 4532 0151 1283 0366")
    assert [(s.type, s.value) for s in spans] == [("name", "Anna Smit")]
    assert stats["not_verbatim"] == [["card", "4532015112830366"]]
