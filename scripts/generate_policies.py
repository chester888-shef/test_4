"""Expand datasets/policies/facts.json into a long policy handbook with an LLM.

Guard: every number in a generated section must come from facts.json (or be a small list index),
and every number of the section's own facts must appear in it. Otherwise the section is regenerated
with the violations as feedback (max 3 attempts). Resumable: existing sections are skipped.

Usage: python -m scripts.generate_policies [--provider gemini] [--only 3.1,3.2]
"""

import argparse
import asyncio
import json
import re
import time
from pathlib import Path

from app.config import get_settings
from app.providers import build_provider
from app.providers.base import LLMRequest, Message, ProviderError, RateLimitError
from app.providers.logging import JsonlSink, LoggingProvider

PROMPT_VERSION = "policy-gen-v3"  # v3 adds the no-worked-examples rule (only 7.2 was generated with v3)
ROOT = Path("datasets/policies")
OUT_DIR = ROOT / "sections"
NUM_RE = re.compile(r"\d+(?:[.,]\d+)?")
MIN_INTERVAL_S = 4.5  # Gemini flash-lite free tier: 15 RPM
SMALL_INDEXES = {str(i) for i in range(1, 11)}

SYSTEM = (
    "You write internal support policy handbooks for a SaaS company. "
    "Write clear, formal English prose in Markdown. Be detailed: explain the rule, the reasoning, "
    "the step-by-step procedure for support agents, typical customer situations and edge cases, "
    "and example phrasing agents may use."
)


def numbers(text: str) -> set[str]:
    return {n.replace(",", ".") for n in NUM_RE.findall(text)}


def body_numbers(markdown: str) -> set[str]:
    lines = [ln for ln in markdown.splitlines() if not ln.lstrip().startswith("#")]
    return numbers("\n".join(lines))


def build_prompt(product: str, section: dict, feedback: str | None) -> str:
    facts = "\n".join(f"- {f}" for f in section["facts"])
    prompt = (
        f"Product: {product}.\nWrite policy section {section['id']} \"{section['title']}\" "
        f"of about 1200-1400 words.\n\nFACTS (all must be stated, with exactly these values):\n{facts}\n\n"
        "STRICT RULES:\n"
        "- Do not introduce ANY other number, price, percentage, duration, date or limit that is not in the FACTS.\n"
        "- Do not reference other section numbers.\n"
        "- Do not include numeric worked examples or calculations; describe examples in words only.\n"
        "- Start with a level-2 heading: '## {id} {title}'.\n"
    ).replace("{id}", section["id"]).replace("{title}", section["title"])
    if feedback:
        prompt += f"\nYOUR PREVIOUS DRAFT WAS REJECTED: {feedback}\nRewrite the whole section fixing this."
    return prompt


def check(text: str, section: dict, allowed: set[str]) -> str | None:
    found = body_numbers(text)
    extra = sorted(found - allowed - SMALL_INDEXES)
    required = numbers(" ".join(section["facts"]))
    missing = sorted(required - found)
    problems = []
    if extra:
        problems.append(f"it contains numbers not present in the FACTS: {', '.join(extra)}")
    if missing:
        problems.append(f"it omits these required values from the FACTS: {', '.join(missing)}")
    return "; ".join(problems) or None


async def generate_section(provider, product, section, allowed, last_call) -> tuple[str | None, list[str]]:
    feedback, attempts_log = None, []
    for attempt in range(1, 4):
        for backoff in range(5):  # transport-level retries (429/503)
            wait = MIN_INTERVAL_S - (time.monotonic() - last_call[0])
            if wait > 0:
                await asyncio.sleep(wait)
            last_call[0] = time.monotonic()
            try:
                resp = await provider.generate(LLMRequest(
                    messages=[Message("user", build_prompt(product, section, feedback))],
                    system=SYSTEM, temperature=0.4, max_tokens=3000,
                    operation="policy_gen", prompt_version=PROMPT_VERSION))
                break
            except (RateLimitError, ProviderError) as e:
                if not getattr(e, "retryable", False) or backoff == 4:
                    attempts_log.append(f"attempt {attempt}: {type(e).__name__}")
                    return None, attempts_log
                await asyncio.sleep(getattr(e, "retry_after_s", None) or 2 ** (backoff + 2))
        feedback = check(resp.text, section, allowed)
        attempts_log.append(f"attempt {attempt}: {'ok' if not feedback else feedback}")
        if not feedback:
            return resp.text.strip(), attempts_log
    return None, attempts_log


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--provider", default="gemini")
    ap.add_argument("--only", default="")
    args = ap.parse_args()

    data = json.loads((ROOT / "facts.json").read_text())
    allowed = numbers(" ".join(f for s in data["sections"] for f in s["facts"]))
    provider = LoggingProvider(build_provider(args.provider, get_settings()),
                               JsonlSink(Path("runs/policy_gen.jsonl")), run_id=f"policy_gen_{int(time.time())}")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    only = set(filter(None, args.only.split(",")))
    report, last_call = [], [0.0]

    for section in data["sections"]:
        path = OUT_DIR / f"{section['id']}.md"
        if (only and section["id"] not in only) or (not only and path.exists()):
            continue
        text, log = await generate_section(provider, data["product"], section, allowed, last_call)
        report.append({"id": section["id"], "ok": text is not None, "prompt_version": PROMPT_VERSION, "log": log})
        print(section["id"], "OK" if text else "FAILED", "|", log[-1])
        if text:
            path.write_text(text + "\n", encoding="utf-8")

    # Assemble handbook in facts order.
    parts = [f"# {data['product']} Support Policy Handbook\n\n_Synthetic policies for a fictional product. "
             f"Generated from facts.json ({PROMPT_VERSION})._\n"]
    for s in data["sections"]:
        p = OUT_DIR / f"{s['id']}.md"
        if p.exists():
            parts.append(p.read_text(encoding="utf-8"))
    handbook = "\n\n".join(parts)
    (ROOT / "policies.md").write_text(handbook, encoding="utf-8")
    report_path = ROOT / "generation_report.json"
    merged = {r["id"]: r for r in (json.loads(report_path.read_text()) if report_path.exists() else [])}
    merged.update({r["id"]: r for r in report})
    report_path.write_text(json.dumps(sorted(merged.values(), key=lambda r: r["id"]), indent=2))
    words = len(handbook.split())
    print(f"\nsections: {len(parts) - 1}/{len(data['sections'])}, words: {words}, ~pages (500 w/p): {words / 500:.0f}")


if __name__ == "__main__":
    asyncio.run(main())
