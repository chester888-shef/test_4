import copy
import json
from pathlib import Path

import pytest

from evals.gate import gate
from evals.run import OfflineProvider, Incomplete, finish
from evals.score import field_scores, score

META = {"split": "dev", "provider": "gemini", "model": "m", "prompt_version": "v", "offline": True, "measured_at_unix": 1}


def row(i, gold, pred, order_gold=None, order_pred=None):
    def labels(cat, order):
        return {"category": cat, "priority": "P2", "sentiment": "neutral", "language": "en",
                "fields": {"order_id": order, "email": None, "product": None, "amount": None}}
    attempt = {"outcome": "valid", "latency_ms": 100.0, "input_tokens": 10, "output_tokens": 5}
    return {"id": f"T{i}", "kind": "normal", "gold": labels(gold, order_gold),
            "pred": {**labels(pred, order_pred), "status": "ok", "attempts": [attempt]}}


GOOD = [row(i, c, c) for i, c in enumerate(["billing", "refund", "other", "cancellation"] * 5)]


def worse(rows, n):
    bad = copy.deepcopy(rows)
    for r in [r for r in bad if r["gold"]["category"] == "refund"][:n]:
        r["pred"]["category"] = "billing"
    return bad


# ---------- scoring ----------

def test_field_scores_wrong_value_counts_twice_and_empty_is_not_a_hit():
    s = field_scores([("TL-1", "TL-1"), ("TL-2", "TL-9"), (None, "TL-3"), ("TL-4", None), (None, None)])
    assert (s["tp"], s["fp"], s["fn"]) == (1, 2, 2)
    assert s["f1"] == pytest.approx(1 / 3) and s["exact_match"] == pytest.approx(2 / 5)


def test_score_confusion_and_errors():
    m = score([row(1, "billing", "refund", "TL-1", "TL-1"), row(2, "billing", "billing")])
    assert m["confusion"]["billing"] == {**dict.fromkeys(m["confusion"], 0), "refund": 1, "billing": 1}
    assert m["errors"] == [{"id": "T1", "what": "category", "gold": "billing", "pred": "refund"}]
    assert m["tickets_with_every_field_right"] == 1.0


async def test_offline_mode_refuses_to_call_a_model():
    with pytest.raises(Incomplete, match="evals/responses"):
        await OfflineProvider("gemini", "m").generate(None)


def test_first_run_has_no_baseline_and_writes_reports(tmp_path):
    assert finish(GOOD, META, False, tmp_path, tmp_path / "b.json") == 0
    assert "not applied" in (tmp_path / "eval_dev_gemini_1.md").read_text()
    assert "<table>" in (tmp_path / "eval_dev_gemini_1.html").read_text()


# ---------- YOUR PART: gate ----------

@pytest.mark.parametrize("baseline,current,ok", [
    (0.975, 0.980, True),
    (0.975, 0.975, True),
    (0.975, 0.960, True),
    (0.975, 0.900, False),
    (0.900, 0.870, True),    # exactly 3 points: allowed, and a floating-point trap
    (0.900, 0.869, False),
])
def test_gate_rule(baseline, current, ok):
    assert gate(baseline, current) is ok


def test_gate_simulated_regression_fails_the_run(tmp_path):
    """Acceptance test of the assignment: macro-F1 falls by more than 3 points → the command exits with 1."""
    b = tmp_path / "b.json"
    assert finish(GOOD, META, True, tmp_path, b) == 0              # accept the good result as the baseline
    assert finish(worse(GOOD, 3), META, False, tmp_path, b) == 1   # 3 of 5 refunds are now wrong
    assert "FAILED" in (tmp_path / "eval_dev_gemini_1.md").read_text()
    assert json.loads(b.read_text())["dev/m"]["macro_f1"] == 1.0   # a failed run never moves the baseline
