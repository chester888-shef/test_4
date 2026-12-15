"""Score the latest complete triage run with evals/metrics.py, against the CURRENT golden labels
(the copy of the labels inside a run file may be older).

Run: python -m scripts.score_triage [runs/triage_....json]
"""

import json
import sys
from pathlib import Path
from typing import get_args

from app.triage import Category
from evals.metrics import f1_for_class, macro_f1


def latest_complete() -> Path:
    for p in sorted(Path("runs").glob("triage_*.json"), key=lambda p: p.stat().st_mtime, reverse=True):
        if json.loads(p.read_text(encoding="utf-8"))["meta"]["complete"]:
            return p
    sys.exit("no complete triage run in runs/")


path = Path(sys.argv[1]) if len(sys.argv) > 1 else latest_complete()
run = json.loads(path.read_text(encoding="utf-8"))
rows = [r for r in run["tickets"] if "pred" in r]
labels = {g["id"]: g for g in map(json.loads, Path("datasets/labels/golden.jsonl").open(encoding="utf-8"))}
gold, pred = [labels[r["id"]]["category"] for r in rows], [r["pred"]["category"] for r in rows]
classes = list(get_args(Category))

print(f"{path}: {run['meta']['model']}, {run['meta']['prompt_version']}, {run['meta']['split']}, {len(rows)} tickets\n")
for c in classes:
    print(f"{c:16} F1 {f1_for_class(gold, pred, c):.3f}   ({gold.count(c)} tickets)")
print(f"\naccuracy {sum(g == p for g, p in zip(gold, pred)) / len(rows):.3f}\nmacro-F1 {macro_f1(gold, pred, classes):.3f}")

for field, names in (("priority", ("P1", "P2", "P3")), ("sentiment", ("negative", "neutral", "positive"))):
    g, p = [labels[r["id"]][field] for r in rows], [r["pred"][field] for r in rows]
    print(f"{field:9} accuracy {sum(a == b for a, b in zip(g, p)) / len(rows):.3f}   macro-F1 {macro_f1(g, p, list(names)):.3f}")
for field in ("order_id", "email", "product", "amount"):
    same = sum(labels[r["id"]]["fields"][field] == r["pred"]["fields"][field] for r in rows)
    print(f"{field:9} exact match {same}/{len(rows)}")
