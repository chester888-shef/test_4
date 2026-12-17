"""Cost per 1000 tickets, monthly TCO and the break-even point. Everything here is CALCULATED; the inputs are:

- measured: tokens of every call in runs/compare_test_*.json (or of real traffic in Postgres, --from-db);
- public: prices in pricing/*.json, each with a date and a link;
- assumed: ASSUMPTIONS below. Change them there and run the script again.

Formulas
    cost of a call  = (input - cache_read - cache_write) * p_in + cache_read * p_read + cache_write * p_write + output * p_out
    cost of a ticket = all classification calls + all draft calls, retries and rejected drafts included
    month (API)     = cost of a ticket * tickets a day * 30
    month (server)  = instances * price per hour * 730 + work of people
    servers needed  = max(2, tickets a day / tickets a day one server serves at 60% peak use), from scripts/self_hosted_sizing.py
    break-even      = the smallest volume where the servers (and people) cost less than the API; it may not exist
    floor           = server price / tickets at 100% load day and night: no real service can get below it

Run: python -m scripts.cost_table [--from-db] → runs/cost_table_<ts>.json and .md
"""

import argparse
import asyncio
import glob
import json
import math
import time
from pathlib import Path

from app.pricing import prices

ASSUMPTIONS = {
    "tickets_per_day": 3000, "days_per_month": 30, "hours_per_month": 730,
    "every_ticket_gets_a_draft": True,
    "cache": {"hours_of_work": 10, "ttl_min": 5, "prefix_tokens": 3437,
              "why": "all 3000 tickets come within 10 hours, one cache write per 5-minute window, the other drafts read it; "
                     "the prefix was counted by scripts/cache_savings.py"},
    "engineer_usd_per_month": 8000,
    "share_of_engineer": {"bedrock": 0.05, "self_hosted": 0.25},
    "engineer_why": "our guess, not a quote: replace it with the real salary cost of the company",
    "instances": 2, "instances_why": "two, in different zones: one GPU server is one point of failure",
}
BEDROCK = {"amazon.nova-2-lite": "Nova 2 Lite", "anthropic.claude-haiku-5-5": "Claude Haiku 5.5",
           "anthropic.claude-sonnet-5-5": "Claude Sonnet 5.5"}


def per_ticket(calls: list[dict], tickets: int) -> tuple[float, float, float]:
    """(input, output, calls) per ticket."""
    return (sum(c["input_tokens"] for c in calls) / tickets, sum(c["output_tokens"] for c in calls) / tickets, len(calls) / tickets)


def call_cost(p: dict, inp: float, out: float, read: float = 0.0, write: float = 0.0) -> float:
    return ((inp - read - write) * p["input"] + read * p.get("cache_read", p["input"]) + write * p.get("cache_write", p["input"])
            + out * p["output"]) / 1e6


def ticket_cost(p: dict, triage: tuple, draft: tuple, cached: bool) -> dict:
    a = ASSUMPTIONS
    read = write = 0.0
    if cached:
        drafts = a["tickets_per_day"] * draft[2]
        written = min(1.0, a["cache"]["hours_of_work"] * 60 / a["cache"]["ttl_min"] / drafts)  # share of drafts that write
        prefix = a["cache"]["prefix_tokens"] * draft[2]
        read, write = prefix * (1 - written), prefix * written
    t, d = call_cost(p, *triage[:2]), call_cost(p, *draft[:2], read, write)
    return {"triage": t, "draft": d, "total": t + d}


VARIANTS = {"gpt-oss-20b on L40S": ("g6e.2xlarge", "reserved_1y"), "gpt-oss-20b on H100": ("p5.4xlarge", "on_demand"),
            "Qwen3.8-27B on L40S": ("g6e.2xlarge", "reserved_1y"), "Qwen3.8-27B on RTX PRO 6000": ("g7e.2xlarge", "on_demand")}


def latest(pattern: str) -> str:
    return max(glob.glob(pattern), key=lambda p: int(Path(p).stem.rsplit("_", 1)[1]))


def first_cheaper(server_month: float, served: float, api_per_ticket: float, extra_people: float) -> int | None:
    """Tickets a day from which our servers are cheaper; None = not up to a million a day."""
    days = ASSUMPTIONS["days_per_month"]
    for volume in range(1000, 1_000_001, 1000):
        n = max(ASSUMPTIONS["instances"], math.ceil(volume / served))
        if n * server_month + extra_people <= volume * days * api_per_ticket:
            return volume
    return None


def build(triage: tuple, draft: tuple, source: str) -> dict:
    a, per_month = ASSUMPTIONS, ASSUMPTIONS["tickets_per_day"] * ASSUMPTIONS["days_per_month"]
    ec2 = json.loads(Path("pricing/ec2_gpu_eu-central-1.json").read_text())
    people = {k: v * a["engineer_usd_per_month"] for k, v in a["share_of_engineer"].items()}
    api = {}
    for model, p in prices().items():
        for cached in (False, True) if model in BEDROCK else (False,):
            c = ticket_cost(p, triage, draft, cached)
            api[f"{BEDROCK.get(model, model)}{', cache' if cached else ''}"] = {
                "bedrock": model in BEDROCK, "per_1000_usd": {k: v * 1000 for k, v in c.items()}, "models_per_month_usd": c["total"] * per_month,
                "tco_per_month_usd": c["total"] * per_month + people["bedrock"]}
    servers = {}
    for name, i in ec2["instances"].items():
        for plan in ("on_demand", "reserved_1y", "reserved_3y"):
            if i[plan] is not None:
                gpu = i[plan] * a["hours_per_month"] * a["instances"]
                servers[f"{a['instances']}x {name} ({i['gpu'].removeprefix('1x ')}), {plan}"] = {
                    "gpu_per_month_usd": gpu, "tco_per_month_usd": gpu + people["self_hosted"],
                    "per_1000_usd": (gpu + people["self_hosted"]) / per_month * 1000}
    sizing_path = latest("runs/self_hosted_sizing_*.json")
    sizing = json.loads(Path(sizing_path).read_text())
    breakeven = {}
    for variant, (instance, plan) in VARIANTS.items():
        cap, price = sizing["capacity"][variant], ec2["instances"][instance][plan]
        calls_s = sizing["peak"]["tickets_per_day"] * sizing["peak"]["share_in_peak_hour"] * sizing["peak"]["burst_in_peak_hour"] / 3600
        full_day = cap["can"] / (cap["need"] / calls_s) * 86_400
        one = price * a["hours_per_month"]
        row = {"server_per_month_usd": one, "tickets_per_day_per_server": cap["tickets_per_day_at_60pct_peak"], "basis": cap["basis"],
               "marginal_per_1000_usd": one / (cap["tickets_per_day_at_60pct_peak"] * a["days_per_month"]) * 1000,
               "floor_per_1000_usd": one / (full_day * a["hours_per_month"] / 24) * 1000, "break_even_tickets_per_day": {}}
        for m, v in api.items():
            if v["bedrock"]:
                row["break_even_tickets_per_day"][m] = first_cheaper(one, row["tickets_per_day_per_server"], v["per_1000_usd"]["total"] / 1000,
                                                                     people["self_hosted"] - people["bedrock"])
        breakeven[f"{variant}, {plan}"] = row
    return {"calculated_at_unix": int(time.time()), "kind": "CALCULATED, nothing here was measured on Bedrock or on a GPU",
            "tokens_source": source, "tokens_per_ticket": {"triage": triage, "draft": draft, "fields": ["input", "output", "calls"]},
            "assumptions": a, "api": api, "self_hosted": servers, "break_even": breakeven, "sizing_source": sizing_path,
            "prices": ["pricing/bedrock_eu-central-1.json", "pricing/free_apis.json", "pricing/ec2_gpu_eu-central-1.json"]}


def to_markdown(r: dict) -> str:
    t, d = r["tokens_per_ticket"]["triage"], r["tokens_per_ticket"]["draft"]
    out = ["# Cost table", "", f"{r['kind']}. Tokens: `{r['tokens_source']}`; prices: {', '.join(f'`{p}`' for p in r['prices'])}.", "",
           f"Tokens per ticket (in / out / calls): classification {t[0]:.0f} / {t[1]:.0f} / {t[2]:.2f}, draft {d[0]:.0f} / {d[1]:.0f} / {d[2]:.2f}.",
           "", "| Model | classification, $ per 1000 | drafts, $ per 1000 | total, $ per 1000 | models, $ per month | TCO, $ per month |", "|" + "---|" * 6]
    for n, v in r["api"].items():
        c = v["per_1000_usd"]
        out.append(f"| {n} | {c['triage']:.3f} | {c['draft']:.3f} | {c['total']:.3f} | {v['models_per_month_usd']:.0f} | {v['tco_per_month_usd']:.0f} |")
    out += ["", "| Own servers | GPU, $ per month | TCO, $ per month | $ per 1000 tickets |", "|" + "---|" * 4]
    out += [f"| {n} | {v['gpu_per_month_usd']:.0f} | {v['tco_per_month_usd']:.0f} | {v['per_1000_usd']:.2f} |" for n, v in r["self_hosted"].items()]
    models = [m for m, v in r["api"].items() if v["bedrock"]]
    out += ["", "Break-even, tickets a day. The number of servers grows with the volume; people included; — = never, up to a million a day.", "",
            "| Own servers | one server serves, tickets a day | $ per 1000, next server | $ per 1000, floor | " + " | ".join(models) + " |", "|" + "---|" * (len(models) + 4)]
    for s, v in r["break_even"].items():
        be = v["break_even_tickets_per_day"]
        out.append(f"| {s} | {v['tickets_per_day_per_server']:,.0f} | {v['marginal_per_1000_usd']:.2f} | {v['floor_per_1000_usd']:.2f} | "
                   + " | ".join("—" if be[m] is None else f"{be[m]:,}" for m in models) + " |")
    return "\n".join(out + [""])


async def from_db() -> tuple[tuple, tuple, str]:
    import psycopg

    from app.config import get_settings
    async with await psycopg.AsyncConnection.connect(get_settings().database_url) as conn:
        rows = await (await conn.execute(
            "SELECT operation, sum(input_tokens), sum(output_tokens), count(*), count(DISTINCT request_id) FROM llm_calls "
            "WHERE status = 'ok' AND run_id IS NULL AND provider NOT IN ('fake', 'bedrock-fake') "
            "AND operation IN ('triage', 'draft') AND request_id IS NOT NULL GROUP BY 1")).fetchall()
    by = {op: (float(i) / n, float(o) / n, c / n) for op, i, o, c, n in rows}
    if set(by) != {"triage", "draft"}:
        raise SystemExit("llm_calls has no real triage and draft calls yet")
    return by["triage"], by["draft"], "Postgres, table llm_calls"


async def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="A", help="whose tokens to take from runs/compare_test_*.json")
    ap.add_argument("--from-db", action="store_true", help="tokens of real traffic instead of the test run")
    args = ap.parse_args()
    if args.from_db:
        triage, draft, source = await from_db()
    else:
        path = latest("runs/compare_test_*.json")
        c = json.loads(Path(path).read_text())["configs"][args.config]
        triage = per_ticket(c["triage_calls"], len(c["rows"]))
        with_draft = [d for d in c["drafts"] if d["calls"]]
        draft, source = per_ticket([x for d in with_draft for x in d["calls"]], len(with_draft)), f"{path}, configuration {args.config}"
    result = build(triage, draft, source)
    base = Path(f"runs/cost_table_{result['calculated_at_unix']}")
    base.with_suffix(".json").write_text(json.dumps(result, indent=1))
    base.with_suffix(".md").write_text(to_markdown(result))
    print(to_markdown(result) + f"\nraw: {base}.json")


if __name__ == "__main__":
    asyncio.run(main())
