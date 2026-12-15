"""The whole triage evaluation in one command: predictions → metrics → Markdown + HTML report → regression gate.

    python -m evals.run                      dev split, calls the model only for answers we do not have yet
    python -m evals.run --offline            no API key, no network (CI): replays evals/responses/
    python -m evals.run --update-baseline    accept the current macro-F1 as the new baseline (a deliberate step)

Exit code: 0 = ok, 1 = the gate stopped the change, 2 = the evaluation could not be completed.

Model answers are stored in evals/responses/ and belong in git. Their key covers the prompt, the input, the schema
and the model, so after any of these change CI cannot silently reuse old answers: it stops with exit code 2.
"""

import argparse
import asyncio
import json
import shutil
import sys
import time
from dataclasses import asdict
from pathlib import Path

from app.cache import CachingProvider, ResponseCache
from app.config import get_settings
from app.guardrails.input import InputRejected
from app.providers import build_provider
from app.triage import PROMPT_VERSION, triage
from evals.gate import MAX_DROP, gate
from evals.report import sections, to_html, to_markdown
from evals.score import FIELDS, LABELS, score
from scripts.pacing import Paced, QuotaExhausted

DATA, RUNS, HERE = Path("datasets"), Path("runs"), Path("evals")
# The evaluated models are fixed here, not in .env: a result must not depend on someone's local settings.
MODELS = {"gemini": ("gemini_model", "gemini-3.5-flash-lite", 4.2), "groq": ("groq_model", "openai/gpt-oss-20b", 2.1)}


class Incomplete(Exception):
    pass


class OfflineProvider:
    def __init__(self, name: str, model: str):
        self.name, self.model = name, model

    async def generate(self, request):
        raise Incomplete("no stored answer for this prompt/input/model. Run `python -m evals.run` with an API key "
                         "and commit evals/responses/")


class RecordedCache(ResponseCache):
    """Answers used by this evaluation; the local working cache is only a source to copy from."""

    def __init__(self, root: Path, working: ResponseCache | None):
        super().__init__(root)
        self.working, self.used = working, set()

    def get(self, key):
        target = self._path(key)
        if not target.exists() and self.working and self.working._path(key).exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(self.working._path(key), target)
        self.used.add(target)
        return super().get(key)

    def prune(self) -> None:
        for p in self.root.glob("*/*.json"):
            if p not in self.used:
                p.unlink()


def load(split: str) -> tuple[list[dict], dict, dict]:
    ids = set(json.loads((DATA / "splits.json").read_text())[split])
    read = lambda p: [json.loads(l) for l in (DATA / p).open(encoding="utf-8")]
    return ([t for t in read("raw/tickets.jsonl") if t["id"] in ids], {g["id"]: g for g in read("labels/golden.jsonl")},
            {m["id"]: m["kind"] for m in read("raw/generator_meta.jsonl")})


async def predict(split: str, provider) -> list[dict]:
    tickets, gold, kinds = load(split)
    rows = []
    for i, t in enumerate(tickets, 1):
        try:
            r = await triage(t["subject"], t["messages"], [provider])
        except (InputRejected, QuotaExhausted) as e:
            raise Incomplete(f"{t['id']} ({i}/{len(tickets)}): {type(e).__name__} {e}") from e
        last = r.attempts[-1]
        if r.status == "fallback" and last.outcome != "invalid":
            # the provider failed, the model said nothing: scoring it would measure our setup, not the model
            raise Incomplete(f"{t['id']} ({i}/{len(tickets)}): {last.outcome}: {last.detail}")
        rows.append({"id": t["id"], "kind": kinds[t["id"]], "gold": {k: gold[t["id"]][k] for k in (*LABELS, "fields")},
                     "pred": asdict(r)})
        if not last.cache_hit:
            print(f"{i}/{len(tickets)} {t['id']}", flush=True)
    return rows


def check(baseline: dict | None, macro: float) -> dict:
    if baseline is None:
        return {"passed": None, "baseline": None, "max_drop": MAX_DROP}
    return {"passed": gate(baseline["macro_f1"], macro), "baseline": baseline["macro_f1"], "max_drop": MAX_DROP}


def finish(rows: list[dict], meta: dict, update_baseline: bool, out_dir: Path, baselines_path: Path) -> int:
    """Score, write the reports, apply the gate. Returns the exit code."""
    metrics = score(rows)
    macro = metrics["labels"]["category"]["macro_f1"]
    baselines = json.loads(baselines_path.read_text()) if baselines_path.exists() else {}
    key = f"{meta['split']}/{meta['model']}"
    if update_baseline:
        baselines[key] = {"macro_f1": macro, "n": metrics["n"], "prompt_version": meta["prompt_version"]}
        baselines_path.write_text(json.dumps(baselines, indent=2, sort_keys=True) + "\n")
    verdict = check(baselines.get(key), macro)

    out_dir.mkdir(exist_ok=True, parents=True)
    base = out_dir / f"eval_{meta['split']}_{meta['provider']}_{meta['measured_at_unix']}"
    raw = base.with_suffix(".json")
    raw.write_text(json.dumps({"meta": meta, "gate": verdict, "metrics": metrics, "tickets": rows},
                              ensure_ascii=False, indent=1), encoding="utf-8")
    blocks = sections(meta, metrics, verdict)
    base.with_suffix(".md").write_text(to_markdown(blocks, str(raw)), encoding="utf-8")
    base.with_suffix(".html").write_text(to_html(blocks, str(raw)), encoding="utf-8")

    print("\n".join(blocks[0][1]))
    for label, v in metrics["labels"].items():
        print(f"{label:10} accuracy {v['accuracy']:.3f}   macro-F1 {v['macro_f1']:.3f}")
    f1 = metrics["fields"]["all fields together"]["f1"]
    print(f"fields     F1 {'—' if f1 is None else format(f1, '.3f')}\nreport: {base}.md / .html")
    return 1 if verdict["passed"] is False else 0


async def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="dev", choices=["dev", "test"])
    ap.add_argument("--provider", default="gemini", choices=sorted(MODELS))
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--update-baseline", action="store_true")
    args = ap.parse_args()

    setting, model, interval = MODELS[args.provider]
    if args.offline:
        inner, working = OfflineProvider(args.provider, model), None
    else:
        settings = get_settings().model_copy(update={setting: model})
        inner, working = Paced(build_provider(args.provider, settings), interval), ResponseCache()
    cache = RecordedCache(HERE / "responses" / f"{args.split}_{args.provider}", working)
    try:
        rows = await predict(args.split, CachingProvider(inner, cache))
    except Incomplete as e:
        print(f"EVALUATION NOT COMPLETED: {e}", file=sys.stderr)
        return 2
    if not args.offline:
        cache.prune()
    meta = {"split": args.split, "provider": args.provider, "model": model, "prompt_version": PROMPT_VERSION,
            "offline": args.offline, "measured_at_unix": int(time.time())}
    return finish(rows, meta, args.update_baseline, RUNS, HERE / "baseline.json")


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
