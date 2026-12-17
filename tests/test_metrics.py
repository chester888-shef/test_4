import pytest

from evals.metrics import f1_for_class, macro_f1

GOLD = ["refund", "refund", "billing", "other"]
PRED = ["refund", "billing", "refund", "other"]


def test_one_class_example_from_the_docstring():
    assert f1_for_class(GOLD, PRED, "refund") == pytest.approx(0.5)


def test_one_class_perfect():
    assert f1_for_class(GOLD, GOLD, "refund") == 1.0


def test_one_class_precision_and_recall_differ():
    gold = ["refund"] * 10 + ["billing"] * 90
    pred = ["refund"] * 6 + ["billing"] * 4 + ["refund"] * 2 + ["billing"] * 88
    assert f1_for_class(gold, pred, "refund") == pytest.approx(2 / 3)


def test_one_class_nothing_caught_is_zero_not_a_crash():
    assert f1_for_class(["refund", "billing"], ["billing", "billing"], "refund") == 0.0


def test_macro_is_the_plain_average():
    assert macro_f1(GOLD, PRED, ["refund", "billing", "other"]) == pytest.approx(0.5)


def test_macro_exposes_the_always_billing_model():
    gold = (["billing"] * 42 + ["refund"] * 34 + ["technical_issue"] * 34 + ["account_access"] * 22
            + ["cancellation"] * 19 + ["other"] * 18 + ["feature_request"] * 11)
    pred = ["billing"] * 180
    accuracy = sum(g == p for g, p in zip(gold, pred)) / len(gold)
    assert accuracy == pytest.approx(0.233, abs=0.001)
    assert macro_f1(gold, pred, sorted(set(gold))) == pytest.approx(0.054, abs=0.001)
