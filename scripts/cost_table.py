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


def ticket_cost(p: dict, triage: tuple, draft: tuple, cached: bool, *, tickets_per_day: int | None = None,
                token_scale: float = 1.0) -> dict:
    a = ASSUMPTIONS
    volume = a["tickets_per_day"] if tickets_per_day is None else tickets_per_day
    scaled_triage = (triage[0] * token_scale, triage[1] * token_scale)
    scaled_draft = (draft[0] * token_scale, draft[1] * token_scale)
    read = write = 0.0
    if cached:
        drafts = volume * draft[2]
        written = min(1.0, a["cache"]["hours_of_work"] * 60 / a["cache"]["ttl_min"] / drafts)
        prefix = a["cache"]["prefix_tokens"] * draft[2] * token_scale
        read, write = prefix * (1 - written), prefix * written
    t, d = call_cost(p, *scaled_triage), call_cost(p, *scaled_draft, read, write)
    return {"triage": t, "draft": d, "total": t + d}


def api_tco(p: dict, triage: tuple, draft: tuple, cached: bool, *, volume: int, share: float,
            token_scale: float = 1.0, cache_coverage: float | None = None) -> float:
    """TCO/month for one Bedrock model; cache_coverage mixes no-cache and full-cache drafts."""
    if cached and cache_coverage is not None:
        plain = ticket_cost(p, triage, draft, False, tickets_per_day=volume, token_scale=token_scale)["total"]
        full = ticket_cost(p, triage, draft, True, tickets_per_day=volume, token_scale=token_scale)["total"]
        per_ticket = plain * (1 - cache_coverage) + full * cache_coverage
    else:
        per_ticket = ticket_cost(p, triage, draft, cached, tickets_per_day=volume, token_scale=token_scale)["total"]
    a = ASSUMPTIONS
    return per_ticket * volume * a["days_per_month"] + share * a["engineer_usd_per_month"]


def server_tco(ec2: dict, instance: str, plan: str, cap_tickets_day: float, volume: int, share: float) -> dict:
    """TCO/month for enough identical servers to serve volume, with at least two for availability."""
    a = ASSUMPTIONS
    n = max(a["instances"], math.ceil(volume / cap_tickets_day))
    one = ec2["instances"][instance][plan] * a["hours_per_month"]
    gpu = n * one
    return {"instances": n, "gpu_per_month_usd": gpu, "tco_per_month_usd": gpu + share * a["engineer_usd_per_month"]}


VARIANTS = {"gpt-oss-20b on L40S": ("g6e.2xlarge", "reserved_1y"), "gpt-oss-20b on H100": ("p5.4xlarge", "on_demand"),
            "Qwen3.8-27B on L40S": ("g6e.2xlarge", "reserved_1y"), "Qwen3.8-27B on RTX PRO 6000": ("g7e.2xlarge", "on_demand")}
SENS_TOKEN_SCALES = (0.8, 1.0, 1.2)
SENS_CACHE_COVERAGES = (0.0, 0.5, 1.0)
SENS_VOLUMES = (1000, 3000, 10000)
SENS_SHARES = {"bedrock": (0.0, 0.05, 0.10), "self_hosted": (0.10, 0.25, 0.50)}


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
    api, api_specs = {}, {}
    for model, p in prices().items():
        for cached in (False, True) if model in BEDROCK else (False,):
            label = f"{BEDROCK.get(model, model)}{', cache' if cached else ''}"
            c = ticket_cost(p, triage, draft, cached)
            api[label] = {
                "bedrock": model in BEDROCK, "per_1000_usd": {k: v * 1000 for k, v in c.items()}, "models_per_month_usd": c["total"] * per_month,
                "tco_per_month_usd": c["total"] * per_month + people["bedrock"]}
            api_specs[label] = (model, p, cached)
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

    api_sensitivity = {}
    for label, (model, p, cached) in api_specs.items():
        if model not in BEDROCK:
            continue
        row = {
            "tokenizer_tco": {
                str(scale): round(api_tco(p, triage, draft, cached, volume=a["tickets_per_day"],
                                          share=a["share_of_engineer"]["bedrock"], token_scale=scale), 2)
                for scale in SENS_TOKEN_SCALES},
            "volume_tco": {
                str(volume): round(api_tco(p, triage, draft, cached, volume=volume,
                                           share=a["share_of_engineer"]["bedrock"]), 2)
                for volume in SENS_VOLUMES},
            "engineer_share_tco": {
                str(share): round(api_tco(p, triage, draft, cached, volume=a["tickets_per_day"], share=share), 2)
                for share in SENS_SHARES["bedrock"]},
        }
        if cached:
            row["cache_coverage_tco"] = {
                str(coverage): round(api_tco(p, triage, draft, True, volume=a["tickets_per_day"],
                                             share=a["share_of_engineer"]["bedrock"], cache_coverage=coverage), 2)
                for coverage in SENS_CACHE_COVERAGES}
        api_sensitivity[label] = row

    server_sensitivity = {}
    for variant, (instance, plan) in VARIANTS.items():
        cap = sizing["capacity"][variant]["tickets_per_day_at_60pct_peak"]
        server_sensitivity[f"{variant}, {plan}"] = {
            "volume_tco": {
                str(volume): server_tco(ec2, instance, plan, cap, volume, a["share_of_engineer"]["self_hosted"])
                for volume in SENS_VOLUMES},
            "engineer_share_tco": {
                str(share): server_tco(ec2, instance, plan, cap, a["tickets_per_day"], share)
                for share in SENS_SHARES["self_hosted"]},
        }

    return {"calculated_at_unix": int(time.time()), "kind": "CALCULATED, nothing here was measured on Bedrock or on a GPU",
            "tokens_source": source, "tokens_per_ticket": {"triage": triage, "draft": draft, "fields": ["input", "output", "calls"]},
            "assumptions": a, "api": api, "self_hosted": servers, "break_even": breakeven, "sizing_source": sizing_path,
            "sensitivity": {"token_scales": SENS_TOKEN_SCALES, "cache_coverages": SENS_CACHE_COVERAGES,
                            "volumes": SENS_VOLUMES, "engineer_shares": SENS_SHARES,
                            "api_tco": api_sensitivity, "server_tco": server_sensitivity},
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
    sens = r.get("sensitivity")
    if sens:
        out += ["", "## Sensitivity (CALCULATED)", "",
                "TCO per month; Bedrock includes its engineer share, self-hosted includes its own. Cache coverage mixes "
                "no-cache and full-cache draft costs. Volume keeps the same peak profile per server.", ""]
        out += ["### Tokenizer multiplier (measured tokens × factor) — Bedrock", "",
                "| Model | -20% | base | +20% |", "|---|---:|---:|---:|"]
        for name, v in sens["api_tco"].items():
            t = v["tokenizer_tco"]
            out.append(f"| {name} | ${t['0.8']:,.0f} | ${t['1.0']:,.0f} | ${t['1.2']:,.0f} |")
        out += ["", "### Cache coverage — Bedrock models with cache", "",
                "| Model | 0% | 50% | 100% |", "|---|---:|---:|---:|"]
        for name, v in sens["api_tco"].items():
            if "cache_coverage_tco" not in v:
                continue
            c = v["cache_coverage_tco"]
            out.append(f"| {name} | ${c['0.0']:,.0f} | ${c['0.5']:,.0f} | ${c['1.0']:,.0f} |")
        out += ["", "### Volume — TCO/month at 1k / 3k / 10k tickets a day", "",
                "| Plan | 1,000 | 3,000 | 10,000 |", "|---|---:|---:|---:|"]
        for name, v in sens["api_tco"].items():
            c = v["volume_tco"]
            out.append(f"| {name} | ${c['1000']:,.0f} | ${c['3000']:,.0f} | ${c['10000']:,.0f} |")
        for name, v in sens["server_tco"].items():
            c = v["volume_tco"]
            out.append(f"| {name} (servers {c['1000']['instances']}/{c['3000']['instances']}/{c['10000']['instances']}) | "
                       f"${c['1000']['tco_per_month_usd']:,.0f} | ${c['3000']['tco_per_month_usd']:,.0f} | "
                       f"${c['10000']['tco_per_month_usd']:,.0f} |")
        out += ["", "### Engineer share — TCO/month at base volume", "",
                "Bedrock:", "", "| Model | 0% | 5% | 10% |", "|---|---:|---:|---:|"]
        for name, v in sens["api_tco"].items():
            vals = list(v["engineer_share_tco"].values())
            out.append(f"| {name} | ${vals[0]:,.0f} | ${vals[1]:,.0f} | ${vals[2]:,.0f} |")
        out += ["", "Self-hosted:", "", "| Plan | 10% | 25% | 50% |", "|---|---:|---:|---:|"]
        for name, v in sens["server_tco"].items():
            vals = [x["tco_per_month_usd"] for x in v["engineer_share_tco"].values()]
            out.append(f"| {name} | ${vals[0]:,.0f} | ${vals[1]:,.0f} | ${vals[2]:,.0f} |")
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
