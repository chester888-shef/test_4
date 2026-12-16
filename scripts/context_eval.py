"""Compare strategies for long context.

A. History: the 12 threads, with their RAW history (every reply quotes everything before it). The history is made to fit
   by a strategy, then the real triage (triage-v2, Gemini) runs on it. Two budgets: the 8K model of app/context.py,
   and a stress budget where even the cleaned thread does not fit. Quality = category and fields against the labels;
   the order number usually stands only in the FIRST message, so it shows what a strategy loses.
B. Policy: for the 30 tickets with key points, does the policy text that fits into an 8K draft budget contain the sections
   the key points name? No generation needed, only embeddings.

Run: python -m scripts.context_eval   (cached; about 100 model calls on the first run)
Output: runs/context_eval_<ts>.json / .md
"""

import asyncio
import json
import re
import statistics
import time
from pathlib import Path

from app.cache import CachingProvider, ResponseCache
from app.config import get_settings
from app.context import LIMITS, plan_budget
from app.draft import INSTRUCTIONS
from app.embeddings import Embedder
from app.guardrails.input import detect_language, html_to_text, prepare, strip_quoted
from app.guardrails.output import load_policy
from app.guardrails.pii import RegexPIIDetector, redact
from app.history import Chunk, Msg, handbook_chunks, pick, render, rolling_summary, sliding_window
from app.providers import build_provider
from app.providers.base import LLMRequest, Message
from app.tokens import _harmony
from app.triage import SYSTEM, SafeTicket, triage_safe
from scripts.pacing import Paced

DATA, RUNS = Path("datasets"), Path("runs")
FIELDS = ("order_id", "amount", "product")
STRESS = 400  # tokens for the history: smaller than every cleaned thread of the dataset


def tok(text: str) -> int:
    return len(_harmony().encode(text, disallowed_special=()))


def visible(m: dict) -> str:
    return html_to_text(m["body"])[0] if m["content_type"] == "text/html" else m["body"]


def clean(text: str) -> str:
    try:
        return prepare(text).text
    except Exception:  # an empty or quote-only message
        return strip_quoted(text)


async def history_part(provider, embedder, summarizer) -> dict:
    read = lambda p: [json.loads(l) for l in (DATA / p).open(encoding="utf-8")]
    gold = {g["id"]: g for g in read("labels/golden.jsonl")}
    threads = [t for t in read("raw/tickets.jsonl") if len(t["messages"]) >= 8]
    rows = []
    for t in threads:
        msgs = [Msg(m["role"], visible(m)) for m in t["messages"]]
        last = max(i for i, m in enumerate(t["messages"]) if m["role"] == "customer")
        current, history = clean(msgs[last].text), msgs[:last]
        full = render(history)
        allowances = {"8k": plan_budget(LIMITS["small-8k"], tok, SYSTEM, current, "", full, output=1024).history,
                      "stress": STRESS}
        qvec = (await embedder.embed([current], "RETRIEVAL_QUERY"))[0]
        hchunks = [Chunk("history", i, m.role, clean(m.text)) for i, m in enumerate(history) if clean(m.text)]
        hvecs = await embedder.embed([c.text for c in hchunks], "RETRIEVAL_DOCUMENT")
        for setting, allowance in allowances.items():
            variants = {"full history (no limit)": (full, {})} if setting == "8k" else {}
            variants["1 sliding window"] = (render(sliding_window(history, allowance, tok)), {})
            variants["2 dedup + summary"] = await rolling_summary(history, allowance, tok, summarizer, clean)
            chosen = pick(qvec, hchunks, hvecs, allowance, tok)
            variants["3 retrieval"] = ("\n\n".join(f"{c.title}: {c.text}" for c in chosen), {"kept": len(chosen)})
            for name, (text, info) in variants.items():
                prompt_text = f"Subject: {t['subject'] or '-'}\n\n{text}\n\ncustomer: {current}".replace("\n\n\n", "\n\n")
                safe = SafeTicket(redact(prompt_text, RegexPIIDetector()), detect_language(current), "clean")
                r = await triage_safe(safe, [provider])
                g = gold[t["id"]]
                a = r.attempts[-1]
                rows.append({"id": t["id"], "setting": setting, "strategy": name, "allowance": allowance,
                             "history_tokens": tok(text), "fits": tok(text) <= allowance or setting == "8k" and name.startswith("full"),
                             "category_ok": r.category == g["category"],
                             **{f"{f}_ok": r.fields[f] == g["fields"][f] for f in FIELDS},
                             "gold": {"category": g["category"], **{f: g["fields"][f] for f in FIELDS}},
                             "pred": {"category": r.category, **{f: r.fields[f] for f in FIELDS}},
                             "input_tokens": a.input_tokens, "output_tokens": a.output_tokens,
                             "latency_ms": a.latency_ms, "status": r.status, **info})
                print(t["id"], setting, name, r.category, r.fields["order_id"], flush=True)
    return {"rows": rows, "summarizer_calls": summarizer.calls, "summarizer_tokens": summarizer.tokens}


class Summarizer:
    def __init__(self, provider):
        self.provider, self.calls, self.tokens = provider, 0, [0, 0]

    async def __call__(self, summary: str, messages: str, words: int) -> str:
        from app.history import SUMMARY_PROMPT_VERSION, SUMMARY_SYSTEM
        text = json.dumps({"summary_so_far": summary or "(none)", "next_messages": messages}, ensure_ascii=False)
        safe = redact(text, RegexPIIDetector())
        resp = await self.provider.generate(LLMRequest(
            messages=[Message("user", safe.text)], system=SUMMARY_SYSTEM.format(words=words), max_tokens=600,
            operation="summary", prompt_version=SUMMARY_PROMPT_VERSION))
        self.calls += 1
        self.tokens[0] += resp.usage.input_tokens or 0
        self.tokens[1] += resp.usage.output_tokens or 0
        return resp.text.strip()


async def policy_part(embedder) -> dict:
    read = lambda p: [json.loads(l) for l in (DATA / p).open(encoding="utf-8")]
    gold = {g["id"]: g for g in read("labels/golden.jsonl") if g["key_points"]}
    tickets = {t["id"]: t for t in read("raw/tickets.jsonl")}
    facts = load_policy(get_settings().policy_facts_path)
    fact_chunks = [Chunk("policy", i, sid, text) for i, (sid, text) in enumerate(
        (s.split(" ", 1)[0].lstrip("§"), s) for s in facts.text.split("\n\n"))]
    book = handbook_chunks((DATA / "policies/policies.md").read_text(encoding="utf-8"))
    fvecs = await embedder.embed([c.text for c in fact_chunks], "RETRIEVAL_DOCUMENT")
    bvecs = await embedder.embed([f"{c.title}: {c.text}" for c in book], "RETRIEVAL_DOCUMENT")
    section = lambda title: title.split(" ", 1)[0]
    rows = []
    for i, g in gold.items():
        t = tickets[i]
        current = clean(visible([m for m in t["messages"] if m["role"] == "customer"][-1]))
        allowance = plan_budget(LIMITS["small-8k"], tok, INSTRUCTIONS, current, facts.text, "", output=800).policy
        need = {s for p in g["key_points"] for s in re.findall(r"\d+\.\d+", p)} & set(facts.claims)  # real section ids only
        qvec = (await embedder.embed([current], "RETRIEVAL_QUERY"))[0]
        got = {}
        used = 0
        first = []
        for c in fact_chunks:  # baseline: the policy from the top until the allowance is used
            if used + tok(c.text) > allowance:
                break
            first.append(c)
            used += tok(c.text)
        got["facts, from the top"] = [c.title for c in first]
        got["facts, retrieval"] = [c.title for c in pick(qvec, fact_chunks, fvecs, allowance, tok)]
        got["handbook, retrieval"] = sorted({section(c.title) for c in pick(qvec, book, bvecs, allowance, tok)})
        rows.append({"id": i, "allowance": allowance, "need": sorted(need),
                     **{k: {"sections": v, "recall": len(need & set(v)) / len(need) if need else None}
                        for k, v in got.items()}})
    return {"rows": rows, "facts_tokens": tok(facts.text), "handbook_tokens": sum(tok(c.text) for c in book)}


async def main() -> None:
    settings = get_settings()
    provider = CachingProvider(Paced(build_provider("gemini", settings), 4.2), ResponseCache())
    embedder = Embedder(settings.gemini_api_key)
    t0 = time.time()
    history = await history_part(provider, embedder, Summarizer(provider))
    policy = await policy_part(embedder)
    ts = int(time.time())
    out = RUNS / f"context_eval_{ts}"
    result = {"measured_at_unix": ts, "model": provider.model, "embedding_calls": embedder.calls,
              "seconds": round(time.time() - t0), "history": history, "policy": policy}
    out.with_suffix(".json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")

    lines = ["# Long context: strategies", "", f"Source: `{out.with_suffix('.json')}`. Model {provider.model}.", ""]
    rows = history["rows"]
    for setting in ("8k", "stress"):
        part = [r for r in rows if r["setting"] == setting]
        lines += [f"## History, budget {setting} ({len({r['id'] for r in part})} threads)", "",
                  "| strategy | history tokens, median | category | order_id | amount | product | input tokens, mean | latency p50 ms |",
                  "|---|---|---|---|---|---|---|---|"]
        for name in dict.fromkeys(r["strategy"] for r in part):
            s = [r for r in part if r["strategy"] == name]
            ok = lambda k: f"{sum(r[k] for r in s)}/{len(s)}"
            lat = [r["latency_ms"] for r in s if r["latency_ms"]]
            lines.append(f"| {name} | {statistics.median(r['history_tokens'] for r in s):.0f} | {ok('category_ok')} | "
                         f"{ok('order_id_ok')} | {ok('amount_ok')} | {ok('product_ok')} | "
                         f"{statistics.mean(r['input_tokens'] or 0 for r in s):.0f} | {statistics.median(lat) if lat else 0:.0f} |")
        lines.append("")
    lines += [f"Summary calls: {history['summarizer_calls']}, tokens in/out {history['summarizer_tokens']}.", "",
              "## Policy for an 8K draft budget (30 tickets with key points)", "",
              f"Facts {policy['facts_tokens']} tokens, handbook {policy['handbook_tokens']} tokens.", "",
              "| strategy | sections named in key points that made it in |", "|---|---|"]
    for k in ("facts, from the top", "facts, retrieval", "handbook, retrieval"):
        rec = [r[k]["recall"] for r in policy["rows"] if r[k]["recall"] is not None]
        lines.append(f"| {k} | {statistics.mean(rec):.2f} (mean of {len(rec)} tickets) |")
    out.with_suffix(".md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    asyncio.run(main())
