"""30 drafts for calibrating the LLM judge against a human (the 30 tickets that have key points).

20 come from the real service (app/draft.py), 10 from the same model WITHOUT the policy and without output checks.
Why: if every draft is good, a judge that always says "good" agrees with the human by accident and kappa means nothing.
The mix is seeded; the scoring page does not show which draft is which.

Run: python -m scripts.make_calibration_drafts → datasets/drafts/calibration.jsonl  (about 60 model calls, cached)
"""

import asyncio
import json
import random
from pathlib import Path

from app.cache import CachingProvider, ResponseCache
from app.config import get_settings
from app.draft import LANGUAGES, PROMPT_VERSION, draft
from app.guardrails.output import load_policy
from app.guardrails.pii import restore
from app.providers import build_provider
from app.providers.base import LLMRequest, Message
from app.triage import make_safe
from scripts.pacing import Paced

DATA, OUT = Path("datasets"), Path("datasets/drafts/calibration.jsonl")
SEED, N_NO_POLICY = 11, 10
NO_POLICY = ("You answer customers of Tasklane, a project-management SaaS. Write a helpful reply to the last customer "
             "message, 60-150 words, plain text, in {language}. Sign as \"Tasklane Support\".")


async def main() -> None:
    read = lambda p: [json.loads(l) for l in (DATA / p).open(encoding="utf-8")]
    tickets = {t["id"]: t for t in read("raw/tickets.jsonl")}
    ids = sorted(g["id"] for g in read("labels/golden.jsonl") if g["key_points"])
    split_of = {i: s for s, xs in json.loads((DATA / "splits.json").read_text()).items() if s in ("dev", "test") for i in xs}
    rng = random.Random(SEED)
    no_policy = {i for s in ("dev", "test") for i in rng.sample([x for x in ids if split_of[x] == s], N_NO_POLICY // 2)}

    settings = get_settings()
    policy = load_policy(settings.policy_facts_path)
    provider = CachingProvider(Paced(build_provider("gemini", settings), 4.2), ResponseCache())

    rows = []
    for n, i in enumerate(ids, 1):
        safe = make_safe(tickets[i]["subject"], tickets[i]["messages"])
        row = {"id": i, "split": split_of[i], "model": provider.model}
        if i not in no_policy:
            last = {}
            async for last in draft(safe, [provider], policy):
                pass
            if last["type"] == "done":
                row |= {"config": PROMPT_VERSION, "text": last["text"], "sources": last["sources"], "versions": last["versions"]}
            else:  # the service refused to draft: the human still needs something to score
                row["service_refused"] = last["reason"]
        if "text" not in row:
            system = NO_POLICY.format(language=LANGUAGES.get(safe.language, "English"))
            resp = await provider.generate(LLMRequest(
                messages=[Message("user", safe.source.text)], system=system, max_tokens=800,
                operation="draft_no_policy", prompt_version="draft-no-policy-v1"))
            row |= {"config": "no-policy", "text": restore(resp.text, safe.source).text.strip(), "sources": [], "versions": 1}
        rows.append(row)
        print(f"{n}/{len(ids)} {i} ok", flush=True)

    rng.shuffle(rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    print(f"{len(rows)} drafts → {OUT}; refused by the service: {[r['id'] for r in rows if 'service_refused' in r]}")


if __name__ == "__main__":
    asyncio.run(main())
