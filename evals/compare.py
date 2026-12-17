"""Compare whole configurations (model + prompts) on TEST: quality, latency, tokens. Prompts are not tuned on this split.

- classification: all 72 test tickets;
- drafts: the 14 test tickets with key points, graded by the LLM judge (judge-v3, another model than any writer);
- the judge is not calibrated (D-025): its marks only rank configurations roughly, on average.

Run: python -m evals.compare [--only NAME ...] [--split dev] [--limit N]    missing answers are asked from the models
     python -m evals.compare --offline                         no keys, no network: recomputes from evals/responses/compare_<split>/
Output: runs/compare_<split>_<ts>.json (raw: every ticket, draft, mark, call) and .md (tables).
An interrupted run resumes: every answer is stored at once.
"""

import argparse
import asyncio
import json
import statistics
import time
from dataclasses import asdict, dataclass
from pathlib import Path

from app.cache import CachingProvider, ResponseCache
from app.config import get_settings
from app.draft import INSTRUCTIONS, draft
from app.draft import PROMPT_VERSION as DRAFT_VERSION
from app.guardrails.output import load_policy
from app.providers import build_provider
from app.providers.base import LLMResponse
from app.providers.openai_compat import OpenAICompatProvider
from app.structured import StructuredOutputError
from app.triage import PROMPT_VERSION as TRIAGE_VERSION
from app.triage import SYSTEM, build_transcript, make_safe, triage_safe
from evals.judge import CRITERIA, judge, rules_for
from evals.judge import PROMPT_VERSION as JUDGE_VERSION
from evals.run import OfflineProvider, load
from evals.score import pct, score
from evals.variants import DRAFT_V1, DRAFT_V1_VERSION, TRIAGE_SHORT, TRIAGE_SHORT_VERSION
from scripts.pacing import Paced

RUNS, RESPONSES = Path("runs"), Path("evals/responses")
JUDGE_MODEL = "openai/gpt-oss-120b"


@dataclass(frozen=True)
class Config:
    name: str
    provider: str  # gemini | groq
    model: str
    triage_prompt: tuple[str, str] = (TRIAGE_VERSION, SYSTEM)
    draft_prompt: tuple[str, str] = (DRAFT_VERSION, INSTRUCTIONS)
    extra_body: tuple = ()
    triage_from: str | None = None  # drafts use the labels of another configuration: only the draft prompt differs then


CONFIGS = [
    Config("A", "gemini", "gemini-3.5-flash-lite"),
    Config("B", "gemini", "gemini-3.5-flash-lite", (TRIAGE_SHORT_VERSION, TRIAGE_SHORT), (DRAFT_V1_VERSION, DRAFT_V1),
           triage_from="A"),
    Config("C", "gemini", "gemini-3.1-flash-lite"),
    Config("D", "groq", "openai/gpt-oss-20b"),
    Config("E", "groq", "qwen/qwen3.8-27b", extra_body=(("reasoning_effort", "none"),)),
]


class Recorder:
    """Remembers every call with its tokens and the latency measured when the answer was first received."""

    def __init__(self, inner):
        self.inner, self.name, self.model, self.calls = inner, inner.name, inner.model, []

    def _add(self, request, r: LLMResponse) -> None:
        self.calls.append({"operation": request.operation, "prompt_version": request.prompt_version, "model": self.model,
                           "input_tokens": r.usage.input_tokens, "output_tokens": r.usage.output_tokens,
                           "cached_tokens": r.usage.cached_tokens, "cache_hit": bool(r.raw.get("cache_hit")),
                           "latency_ms": r.raw.get("original_latency_ms", r.latency_ms)})

    async def generate(self, request):
        r = await self.inner.generate(request)
        self._add(request, r)
        return r

    async def stream(self, request):
        async for item in self.inner.stream(request):
            if isinstance(item, LLMResponse):
                self._add(request, item)
            yield item


def provider_for(c: Config, offline: bool):
    if offline:
        return OfflineProvider(c.provider, c.model)
    s = get_settings()
    if c.provider == "gemini":
        return Paced(build_provider("gemini", s.model_copy(update={"gemini_model": c.model})), 4.2)
    return Paced(OpenAICompatProvider("groq", c.model, s.groq_api_key, s.groq_base_url, s.llm_timeout_s,
                                      extra_body=dict(c.extra_body) or None), 2.1)


def key_points() -> dict[str, list[str]]:
    rows = [json.loads(l) for l in Path("datasets/labels/golden.jsonl").open(encoding="utf-8")]
    return {g["id"]: g["key_points"] for g in rows if g["key_points"]}


async def classify(c: Config, provider, tickets, gold, kinds) -> list[dict]:
    version, system = c.triage_prompt
    rows = []
    for t in tickets:
        r = await triage_safe(make_safe(t["subject"], t["messages"]), [provider], system=system, version=version)
        last = r.attempts[-1]
        if r.status == "fallback" and last.outcome != "invalid":  # the provider failed: this says nothing of the model
            raise RuntimeError(f"{c.name} {t['id']}: {last.outcome} {last.detail}")
        rows.append({"id": t["id"], "kind": kinds[t["id"]], "pred": asdict(r), "result": r,
                     "gold": {k: gold[t["id"]][k] for k in ("category", "priority", "sentiment", "language", "fields")}})
    print(f"{c.name}: classified {len(rows)}", flush=True)
    return rows


async def write(c: Config, provider, tickets, labels: dict, points: dict, judge_provider, facts, policy) -> list[dict]:
    version, instructions = c.draft_prompt
    rows = []
    for t in (t for t in tickets if t["id"] in points):
        safe, before = make_safe(t["subject"], t["messages"]), len(provider.calls)
        async for last in draft(safe, [provider], policy, triaged=labels[t["id"]], instructions=instructions, version=version):
            pass
        if last["type"] == "no_draft" and any("Error" in str(p) for p in last["reason"]):
            raise RuntimeError(f"{c.name} {t['id']}: {last['reason']}")
        row = {"id": t["id"], "outcome": last["type"], "versions": last.get("versions"), "text": last.get("text"),
               "reason": last.get("reason"), "sources": last.get("sources"), "calls": provider.calls[before:], "judge": None}
        if last["type"] == "done":
            try:
                verdict, _ = await judge(judge_provider, build_transcript(t["messages"])[0],
                                         rules_for(points[t["id"]], last["sources"], facts), points[t["id"]], last["text"])
                row["judge"] = verdict.model_dump()
            except StructuredOutputError as e:
                if e.attempts[-1].outcome != "invalid":
                    raise RuntimeError(f"judge {t['id']}: {e}") from e
                row["judge_error"] = str(e)
        rows.append(row)
        print(f"{c.name} {t['id']}: {last['type']}", flush=True)
    return rows


def total_mark(verdict: dict) -> int:
    return sum(verdict[k]["mark"] for k in CRITERIA)


def summary(triage_rows: list[dict], triage_calls: list[dict], drafts: list[dict], common: set[str]) -> dict:
    m = score(triage_rows)
    calls = [x for d in drafts for x in d["calls"]]
    graded = [d for d in drafts if d["judge"]]
    shared = [total_mark(d["judge"]) for d in graded if d["id"] in common]
    mean = lambda xs: statistics.mean(xs) if xs else None
    return {
        "triage": {"n": m["n"], "macro_f1": m["labels"]["category"]["macro_f1"],
                   "accuracy": m["labels"]["category"]["accuracy"], "field_f1": m["fields"]["all fields together"]["f1"],
                   "priority_accuracy": m["labels"]["priority"]["accuracy"],
                   "sentiment_accuracy": m["labels"]["sentiment"]["accuracy"],
                   "valid_first_try": m["run"]["valid_first_try"], "fallback": m["run"]["sent_to_human_fallback"],
                   "latency_p50_ms": m["run"]["latency_p50_ms"], "latency_p95_ms": m["run"]["latency_p95_ms"],
                   "calls": len(triage_calls),
                   "input_tokens_per_ticket": sum(x["input_tokens"] for x in triage_calls) / m["n"],
                   "output_tokens_per_ticket": sum(x["output_tokens"] for x in triage_calls) / m["n"]},
        "drafts": {"n": len(drafts), "done": sum(d["outcome"] == "done" for d in drafts),
                   "rewritten": sum((d["versions"] or 0) > 1 for d in drafts), "graded": len(graded),
                   "judge_mean_of_7": mean([total_mark(d["judge"]) for d in graded]),
                   "judge_mean_common": mean(shared), "common_n": len(shared),
                   "judge_by_criterion": {k: mean([d["judge"][k]["mark"] for d in graded]) for k in CRITERIA},
                   "latency_p50_ms": pct([x["latency_ms"] for x in calls], .5),
                   "latency_p95_ms": pct([x["latency_ms"] for x in calls], .95), "calls": len(calls),
                   "input_tokens_per_ticket": sum(x["input_tokens"] for x in calls) / len(drafts),
                   "output_tokens_per_ticket": sum(x["output_tokens"] for x in calls) / len(drafts)},
    }


def to_markdown(meta: dict, result: dict) -> str:
    f = lambda x, d=3: "—" if x is None else f"{x:.{d}f}"
    out = [f"# Configurations on {meta['split']}", "", f"Judge: {meta['judge']}, {meta['judge_prompt']}, not calibrated (D-025). "
           "Latency: one call, network and free-tier API included, waiting for rate limits excluded.", "", "## Classification", "",
           "| | Model | Prompt | macro-F1 | accuracy | field F1 | valid at first try | p50 / p95, ms | tokens in / out |", "|" + "---|" * 9]
    for n, r in result.items():
        t = r["summary"]["triage"]
        out.append(f"| {n} | {r['model']} | {r['triage_prompt']} | {f(t['macro_f1'])} | {f(t['accuracy'])} | {f(t['field_f1'])} | "
                   f"{t['valid_first_try']}/{t['n']} | {f(t['latency_p50_ms'], 0)} / {f(t['latency_p95_ms'], 0)} | "
                   f"{f(t['input_tokens_per_ticket'], 0)} / {f(t['output_tokens_per_ticket'], 0)} |")
    out += ["", "## Drafts", "", "| | Model | Prompt | drafts | rewritten | judge, of 7 | judge, common tickets | p50 / p95, ms | tokens in / out |",
            "|" + "---|" * 9]
    for n, r in result.items():
        d = r["summary"]["drafts"]
        out.append(f"| {n} | {r['model']} | {r['draft_prompt']} | {d['done']}/{d['n']} | {d['rewritten']} | {f(d['judge_mean_of_7'], 2)} | "
                   f"{f(d['judge_mean_common'], 2)} (n={d['common_n']}) | {f(d['latency_p50_ms'], 0)} / {f(d['latency_p95_ms'], 0)} | "
                   f"{f(d['input_tokens_per_ticket'], 0)} / {f(d['output_tokens_per_ticket'], 0)} |")
    return "\n".join(out + ["", "Tokens: all calls for one ticket, retries and rejected drafts included.", ""])


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="test", choices=["dev", "test"])
    ap.add_argument("--only", nargs="*", default=[c.name for c in CONFIGS])
    ap.add_argument("--limit", type=int, help="smoke check: the first N tickets, nothing is written to runs/")
    ap.add_argument("--offline", action="store_true")
    args = ap.parse_args()

    tickets, gold, kinds = load(args.split)
    points = key_points()
    if args.limit:
        with_points = [t for t in tickets if t["id"] in points]
        tickets = with_points[:args.limit]
    facts = {s["id"]: s for s in json.loads(Path("datasets/policies/facts.json").read_text(encoding="utf-8"))["sections"]}
    policy = load_policy("datasets/policies/facts.json")
    cache = ResponseCache(RESPONSES / f"compare_{args.split}")
    chosen = [c for c in CONFIGS if c.name in args.only]
    paced = {c.name: provider_for(c, args.offline) for c in chosen}
    recorders = {n: Recorder(CachingProvider(p, cache)) for n, p in paced.items()}
    judge_inner = OfflineProvider("groq", JUDGE_MODEL) if args.offline else Paced(build_provider(
        "judge", get_settings().model_copy(update={"groq_judge_model": JUDGE_MODEL})), 2.1)
    judge_provider = CachingProvider(judge_inner, cache)
    classified: dict[str, asyncio.Future] = {c.name: asyncio.get_running_loop().create_future() for c in chosen}

    async def run(c: Config) -> dict:
        try:
            rows = await classify(c, recorders[c.name], tickets, gold, kinds)
            classified[c.name].set_result({r["id"]: r["result"] for r in rows})
        except BaseException as e:
            classified[c.name].set_exception(e)
            raise
        triage_calls = list(recorders[c.name].calls)
        labels = await classified[c.triage_from or c.name]
        drafts = await write(c, recorders[c.name], tickets, labels, points, judge_provider, facts, policy)
        return {"rows": [{k: v for k, v in r.items() if k != "result"} for r in rows], "triage_calls": triage_calls, "drafts": drafts}

    async def same_key(group: list[Config]) -> list:
        """One after another: two configurations of one model share its limit."""
        return [await run(c) for c in group]

    groups = [[c for c in chosen if c.model == m] for m in dict.fromkeys(c.model for c in chosen)]
    done = await asyncio.gather(*(same_key(g) for g in groups), return_exceptions=True)
    failed = [e for e in done if isinstance(e, BaseException)]
    for e in failed:
        print(f"NOT COMPLETED: {type(e).__name__}: {e}", flush=True)
    if failed:
        raise SystemExit("Stored answers are kept. Run the same command again to continue.")
    raw = {c.name: r for g, rs in zip(groups, done) for c, r in zip(g, rs)}
    raw = {c.name: raw[c.name] for c in chosen}
    common = set.intersection(*({d["id"] for d in r["drafts"] if d["judge"]} for r in raw.values()))
    result = {c.name: {"provider": c.provider, "model": c.model, "triage_prompt": c.triage_prompt[0], "draft_prompt": c.draft_prompt[0],
                       "options": dict(c.extra_body), "waited_for_limits_s": getattr(paced[c.name], "waited_s", None),
                       "summary": summary(raw[c.name]["rows"], raw[c.name]["triage_calls"], raw[c.name]["drafts"], common),
                       **raw[c.name]} for c in chosen}
    meta = {"split": args.split, "judge": JUDGE_MODEL, "judge_prompt": JUDGE_VERSION, "offline": args.offline,
            "measured_at_unix": int(time.time())}
    md = to_markdown(meta, result)
    print(md)
    if args.limit:
        return
    base = RUNS / f"compare_{args.split}_{meta['measured_at_unix']}"
    base.with_suffix(".json").write_text(json.dumps({"meta": meta, "configs": result}, ensure_ascii=False, indent=1), encoding="utf-8")
    base.with_suffix(".md").write_text(md + f"\nRaw data: `{base}.json`\n", encoding="utf-8")
    print(f"raw: {base}.json")


if __name__ == "__main__":
    asyncio.run(main())
