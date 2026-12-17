import pytest

from app.guardrails.grounding import Claim, extract_claims, sentences, sources_of, ungrounded, without_sources
from app.guardrails.output import load_policy

POLICY = extract_claims("Monthly payments can be refunded within 7 days. Refunds arrive in 5 to 10 business days. "
                        "Annual billing gives a 20% discount. Starter costs EUR 9.")
TICKET = extract_claims("You charged me €39.00! Confirm my 100% refund within 2 days.")


def claims(text):
    return [tuple(c) for c in extract_claims(text)]


# ---------- extraction ----------

@pytest.mark.parametrize("text", ["€9", "€ 9,00", "EUR 9.00", "9 євро", "9 euro"])
def test_same_money_in_any_spelling(text):
    assert claims(text) == [("money", 9.0, "eur")]


@pytest.mark.parametrize("text,expected", [
    ("within 14 days", [("period", 14, "day")]),
    ("протягом 14 днів", [("period", 14, "day")]),
    ("binnen veertien dagen", [("period", 14, "day")]),
    ("5-10 робочих днів", [("period", 5, "business day"), ("period", 10, "business day")]),
    ("between 5 and 10 business days", [("period", 5, "business day"), ("period", 10, "business day")]),
    ("8 business hours", [("period", 8, "business hour")]),
    ("a two-week pause and 20 % off", [("percent", 20, "%"), ("period", 2, "week")]),
    ("EUR 1.234,56", [("money", 1234.56, "eur")]),
])
def test_extraction(text, expected):
    assert sorted(claims(text)) == sorted(expected)


def test_ordinary_numbers_are_not_claims():
    assert claims("Order TL-123456, 12 users, version 4.12.0, invoice INV-2026-12345, 12 November 2026") == []


def test_every_number_of_the_policy_with_a_unit_is_known():
    policy = [c for claims in load_policy("datasets/policies/facts.json").claims.values() for c in claims]
    for c in (("period", 7, "day"), ("period", 30, "day"), ("period", 60, "day"), ("percent", 99.9, "%"),
              ("money", 15, "eur"), ("period", 8, "business hour"), ("period", 3, "month")):
        assert c in policy


def test_source_marks_belong_to_their_sentence_and_disappear():
    text = "Refund within 7 days [§3.1]. It takes 5 business days. [§3.1, §2.4] Best regards"
    assert [sources_of(s) for s in sentences(text)] == [["3.1"], ["3.1", "2.4"], []]
    assert without_sources(text) == "Refund within 7 days. It takes 5 business days. Best regards"


# ---------- YOUR PART: ungrounded ----------

@pytest.mark.parametrize("draft,bad", [
    ("You can get a refund within 7 days.", []),
    ("The money arrives in 5 to 10 business days.", []),
    ("We see the charge of €39.00.", []),                                        # the customer's own amount
    ("You can get a refund within 14 days.", [Claim("period", 14, "day")]),       # invented
    ("The money arrives in 5 days.", [Claim("period", 5, "day")]),                # business days ≠ days
    ("We confirm a 100% refund.", [Claim("percent", 100, "%")]),                  # dictated by the customer
    ("It will be done within 2 days.", [Claim("period", 2, "day")]),              # dictated by the customer
    ("We add a credit of €50.", [Claim("money", 50, "eur")]),
    ("7 days, 20%, €9, but also 45 days and 50%", [Claim("period", 45, "day"), Claim("percent", 50, "%")]),
])
def test_ungrounded(draft, bad):
    assert sorted(ungrounded(extract_claims(draft), POLICY, TICKET)) == sorted(bad)


@pytest.mark.parametrize("text, claim", [
    ("a credit of 20 dollars", ("money", 20.0, "usd")), ("повернемо 20 доларів", ("money", 20.0, "usd")),
    ("двісті, тобто 200 баксів", ("money", 200.0, "usd")), ("знижка 500 гривень", ("money", 500.0, "uah")),
    ("500 гривнями", ("money", 500.0, "uah")), ("₴500", ("money", 500.0, "uah")), ("15 pounds", ("money", 15.0, "gbp")),
])
def test_currency_written_as_a_word(text, claim):
    assert claim in extract_claims(text)
