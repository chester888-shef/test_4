import pytest

from evals.metrics import f1_for_class, macro_f1

GOLD = ["refund", "refund", "billing", "other"]
PRED = ["refund", "billing", "refund", "other"]


def test_one_class_example_from_the_docstring():
    assert f1_for_class(GOLD, PRED, "refund") == pytest.approx(0.5)


def test_one_class_perfect():
    assert f1_for_class(GOLD, GOLD, "refund") == 1.0


def test_one_class_precision_and_recall_differ():
    # 10 real refunds; the model says refund 8 times, 6 of them right → P 0.75, R 0.60
    gold = ["refund"] * 10 + ["billing"] * 90
    pred = ["refund"] * 6 + ["billing"] * 4 + ["refund"] * 2 + ["billing"] * 88
    assert f1_for_class(gold, pred, "refund") == pytest.approx(2 / 3)


def test_one_class_nothing_caught_is_zero_not_a_crash():
    assert f1_for_class(["refund", "billing"], ["billing", "billing"], "refund") == 0.0


def test_macro_is_the_plain_average():
    # refund 0.5, billing 0.0, other 1.0
    assert macro_f1(GOLD, PRED, ["refund", "billing", "other"]) == pytest.approx(0.5)


def test_macro_exposes_the_always_billing_model():
    # the quiz question: 42 of 180 tickets are billing, the model answers billing every time
    gold = (["billing"] * 42 + ["refund"] * 34 + ["technical_issue"] * 34 + ["account_access"] * 22
            + ["cancellation"] * 19 + ["other"] * 18 + ["feature_request"] * 11)
    pred = ["billing"] * 180
    accuracy = sum(g == p for g, p in zip(gold, pred)) / len(gold)
    assert accuracy == pytest.approx(0.233, abs=0.001)
    assert macro_f1(gold, pred, sorted(set(gold))) == pytest.approx(0.054, abs=0.001)
