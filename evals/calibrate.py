"""Compare the LLM judge with the human on the calibration drafts.

The judge prompt may be changed only after looking at DEV; TEST is run once, with the final prompt.
Run: python -m evals.calibrate --split dev [--judge-only]
Output: runs/judge_<version>_<split>_<ts>.json, also when only the judge runs.
"""

import argparse
import asyncio
import json
import time
from dataclasses import asdict
from pathlib import Path

from app.cache import CachingProvider, ResponseCache
from app.config import get_settings
from app.providers import build_provider
from app.structured import StructuredOutputError
from app.triage import build_transcript
from evals.judge import CRITERIA, PROMPT_VERSION, judge, rules_for
from scripts.pacing import Paced, QuotaExhausted

DATA, RUNS = Path("datasets"), Path("runs")


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="dev", choices=["dev", "test"])
    ap.add_argument("--judge-only", action="store_true", help="collect the judge's marks, print no comparison")
    args = ap.parse_args()
    read = lambda p: [json.loads(l) for l in (DATA / p).open(encoding="utf-8")]
    tickets = {t["id"]: t for t in read("raw/tickets.jsonl")}
    gold = {g["id"]: g for g in read("labels/golden.jsonl")}
    human = {s["id"]: s["scores"] for s in read("labels/draft_scores.jsonl")}
    facts = {s["id"]: s for s in json.loads((DATA / "policies/facts.json").read_text(encoding="utf-8"))["sections"]}
    drafts = [d for d in read("drafts/calibration.jsonl") if d["split"] == args.split]
    provider = CachingProvider(Paced(build_provider("judge", get_settings()), 2.1), ResponseCache())

    rows = []
    for d in drafts:
        points = gold[d["id"]]["key_points"]
        try:
            verdict, attempts = await judge(provider, build_transcript(tickets[d["id"]]["messages"])[0],
                                            rules_for(points, d["sources"], facts), points, d["text"])
        except (QuotaExhausted, StructuredOutputError) as e:
            raise SystemExit(f"stopped at {d['id']} ({len(rows)}/{len(drafts)} done): {type(e).__name__} {e}. Rerun to resume.")
        rows.append({"id": d["id"], "human": human[d["id"]], "judge": verdict.model_dump(),
                     "attempts": [asdict(a) for a in attempts]})
        print(f"{len(rows)}/{len(drafts)}", flush=True)

    ts = int(time.time())
    out = RUNS / f"judge_{PROMPT_VERSION}_{args.split}_{ts}.json"
    meta = {"split": args.split, "judge": provider.model, "prompt_version": PROMPT_VERSION, "n": len(rows), "measured_at_unix": ts}
    result = {"meta": meta, "tickets": rows}
    if not args.judge_only:
        from evals.agreement import cohen_kappa, interval, weighted_kappa
        result["agreement"] = {}
        for c in CRITERIA:
            h, j = [r["human"][c] for r in rows], [r["judge"][c]["mark"] for r in rows]
            result["agreement"][c] = {"equal": sum(x == y for x, y in zip(h, j)) / len(rows), "kappa": cohen_kappa(h, j),
                                      "weighted_kappa": weighted_kappa(h, j), "human_mean": sum(h) / len(h),
                                      "judge_mean": sum(j) / len(j)}
            low, high = interval(weighted_kappa, h, j)
            result["agreement"][c]["weighted_kappa_95"] = [low, high]
            print(c, {k: round(v, 3) for k, v in result["agreement"][c].items() if k != "weighted_kappa_95"},
                  f"95% [{low:.2f}; {high:.2f}]")
        print(f"mean weighted kappa {sum(v['weighted_kappa'] for v in result['agreement'].values()) / len(CRITERIA):.3f}")
    out.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"raw: {out}")


if __name__ == "__main__":
    asyncio.run(main())
