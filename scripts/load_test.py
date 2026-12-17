"""Load test of OUR service against a fake model. It measures queue, backpressure, retries, timeouts and the circuit
breaker; it says nothing about the speed of a real model. No external API is called.

The real FastAPI app runs under uvicorn, requests go over HTTP, every model call is logged to Postgres. A ticket is one
POST /draft = classification + draft = 2 model calls. Arrivals are random (Poisson), like real customers.

Run: python -m scripts.load_test → runs/loadtest_<ts>.json and .md
"""

import asyncio
import json
import random
import resource
import time
from collections import Counter
from pathlib import Path

import httpx
import uvicorn

from app.db import PostgresSink
from app.gate import Gate
from app.main import Routes, app
from app.providers.fake import FakeProvider
from app.providers.logging import LoggingProvider
from app.reliability import BreakerProvider, CircuitBreaker, RetryingProvider
from evals.score import pct

PORT = 8011
MODEL_S, SIGMA, CAPACITY = 1.0, 0.35, 32   # one call: median 1 s; the "server" runs 32 calls at once
CLIENT_TIMEOUT_S = 70
DRAFT = ("Hello, thank you for writing to us. A colleague will look at your case and reply to you here. "
         "Please tell us which browser you use and when you first saw the problem. Tasklane Support")


class Watched(CircuitBreaker):
    opened = 0

    def on_failure(self) -> None:
        was = self.state
        super().on_failure()
        self.opened += self.state == "open" and was != "open"


def tickets() -> list[dict]:
    """English dev tickets: the fake always answers in English."""
    read = lambda p: [json.loads(l) for l in Path("datasets", p).open(encoding="utf-8")]
    dev = set(json.loads(Path("datasets/splits.json").read_text())["dev"])
    good = {g["id"] for g in read("labels/golden.jsonl") if g["language"] == "en"} & dev
    return [{"subject": t["subject"], "messages": [{"role": m["role"], "body": m["body"], "content_type": m.get(
        "content_type", "text/plain")} for m in t["messages"]]} for t in read("raw/tickets.jsonl") if t["id"] in good]


async def one(client: httpx.AsyncClient, body: dict, out: list, t0: float) -> None:
    sent = time.monotonic()
    try:
        r = await client.post("/draft", json=body)
        if r.status_code == 200:
            kinds = [l[7:] for l in r.text.splitlines() if l.startswith("event: ")]
            result = "draft" if kinds[-1] == "done" else "no_draft"
        else:
            result = f"{r.status_code} {r.json().get('reason', r.json().get('error'))}"
    except httpx.HTTPError as e:
        result = f"client {type(e).__name__}"
    out.append({"at_s": round(sent - t0, 2), "result": result, "seconds": round(time.monotonic() - sent, 3)})


async def scenario(name: str, what: str, rps: float, seconds: float, bodies: list[dict], sink, *, gate=(32, 64, 5.0),
                   primary: dict | None = None, fallback: bool = False, breaker: bool = True, outage: tuple | None = None,
                   mode: str = "down") -> dict:
    common = {"latency_s": MODEL_S, "latency_sigma": SIGMA, "reply": "ok"}
    first = FakeProvider("fake-primary", **{**common, "capacity": CAPACITY, "timeout_s": 10, "seed": 1, **(primary or {})})
    second = FakeProvider("fake-fallback", **common, capacity=CAPACITY, timeout_s=10, seed=2)
    breakers, stack = [], []
    for p in [first, second][:2 if fallback else 1]:
        b = Watched(threshold=5 if breaker else 10**9, pause_s=10)
        breakers.append(b)
        stack.append(RetryingProvider(BreakerProvider(LoggingProvider(p, sink, run_id=f"loadtest:{name}"), b)))
        p.reply_draft = DRAFT
    app.state.routes = Routes(stack, stack)
    app.state.gate = Gate(*gate)
    rng, rows, tasks, t0 = random.Random(7), [], [], time.monotonic()

    async def fault() -> None:
        start, length = outage
        await asyncio.sleep(start)
        setattr(first, mode, True)
        await asyncio.sleep(length)
        setattr(first, mode, False)

    faults = asyncio.create_task(fault()) if outage else None
    limits = httpx.Limits(max_connections=None, max_keepalive_connections=100)
    async with httpx.AsyncClient(base_url=f"http://127.0.0.1:{PORT}", timeout=CLIENT_TIMEOUT_S, limits=limits) as client:
        at = 0.0
        while (at := at + rng.expovariate(rps)) < seconds:
            await asyncio.sleep(max(0.0, t0 + at - time.monotonic()))
            tasks.append(asyncio.create_task(one(client, rng.choice(bodies), rows, t0)))
        await asyncio.gather(*tasks)
    if faults:
        await faults
    ok = [r["seconds"] for r in rows if r["result"] == "draft"]
    refused = [r["seconds"] for r in rows if r["result"].startswith("503")]
    summary = {"sent": len(rows), "results": dict(Counter(r["result"] for r in rows).most_common()),
               "ok_share": len(ok) / len(rows), "ok_p50_s": pct(ok, .5), "ok_p95_s": pct(ok, .95), "ok_max_s": max(ok, default=None),
               "refused_p95_s": pct(refused, .95), "calls_primary": len(first.calls), "calls_fallback": len(second.calls),
               "breaker_opened": breakers[0].opened, "peak_active": app.state.gate.peak_active,
               "peak_waiting": app.state.gate.peak_waiting, "finished_after_s": round(time.monotonic() - t0, 1)}
    print(name, json.dumps(summary), flush=True)
    return {"name": name, "what": what, "params": {"rps": rps, "seconds": seconds, "gate": gate, "primary": primary,
            "fallback": fallback, "breaker": breaker, "outage": outage, "mode": mode}, "summary": summary, "requests": rows}


def to_markdown(rows: list[dict], raw: str) -> str:
    f = lambda x: "—" if x is None else f"{x:.2f}"
    out = ["# Load test of our service against a fake model", "",
           f"Measured: our code under uvicorn, one process, Postgres log on. The model is fake: median {MODEL_S} s per call, "
           f"{CAPACITY} calls at once. A ticket = 2 calls, so the fake can finish about {CAPACITY / (2 * MODEL_S):.0f} tickets a second "
           "at best. Nothing here describes a real model.", "",
           "| Scenario | tickets/s | sent | draft ready | p50 / p95 / max, s | refused (503) | refusal p95, s | other | calls to primary / fallback | breaker opened | queue peak |",
           "|" + "---|" * 11]
    for r in rows:
        s = r["summary"]
        refused = sum(n for k, n in s["results"].items() if k.startswith("503"))
        other = {k: n for k, n in s["results"].items() if k != "draft" and not k.startswith("503")}
        out.append(f"| {r['name']}: {r['what']} | {r['params']['rps']:g} | {s['sent']} | {s['ok_share']:.1%} | {f(s['ok_p50_s'])} / "
                   f"{f(s['ok_p95_s'])} / {f(s['ok_max_s'])} | {refused} | {f(s['refused_p95_s'])} | "
                   f"{', '.join(f'{k}: {n}' for k, n in other.items()) or '—'} | {s['calls_primary']} / {s['calls_fallback']} | "
                   f"{s['breaker_opened']} | {s['peak_waiting']} |")
    return "\n".join(out + ["", f"Raw data, every request: `{raw}`", ""])


async def main() -> None:
    # client and server share one process: 1252 connections need two files each, the usual limit of 1024 would lie to us
    resource.setrlimit(resource.RLIMIT_NOFILE, (65_536, max(65_536, resource.getrlimit(resource.RLIMIT_NOFILE)[1])))
    server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=PORT, log_level="warning"))
    serving = asyncio.create_task(server.serve())
    while not server.started:
        await asyncio.sleep(0.05)
    sink, bodies, rows = PostgresSink(app.state.pool), tickets(), []
    go = lambda *a, **k: scenario(*a, bodies, sink, **k)
    rows.append(await go("1 twice the peak", "0.5 tickets/s is the planned peak", 1, 30))
    rows.append(await go("2 twenty times the peak", "", 10, 30))
    rows.append(await go("3 overload", "more than the model can do", 40, 30))
    rows.append(await go("4 overload, no limits", "the same without queue limits", 40, 30, gate=(10**6, 10**6, 10**6)))
    rows.append(await go("5 429", "every fifth call is refused with 429", 5, 30, primary={"rate_limit_prob": 0.2}))
    rows.append(await go("6 outage", "primary down 10-30 s, with fallback", 5, 40, fallback=True, outage=(10, 20)))
    rows.append(await go("7 outage, no breaker", "the same without circuit breaker", 5, 40, fallback=True, breaker=False,
                         outage=(10, 20)))
    rows.append(await go("8 outage, no fallback", "primary down 10-30 s, nobody else", 5, 40, outage=(10, 20)))
    rows.append(await go("9 hanging", "primary accepts and never answers, 10-30 s", 5, 40, fallback=True, outage=(10, 20),
                         mode="hanging"))
    rows.append(await go("10 hanging, no breaker", "the same without circuit breaker", 5, 40, fallback=True, breaker=False,
                         outage=(10, 20), mode="hanging"))
    ts = int(time.time())
    raw = Path(f"runs/loadtest_{ts}.json")
    raw.write_text(json.dumps({"measured_at_unix": ts, "fake": {"latency_median_s": MODEL_S, "sigma": SIGMA, "capacity": CAPACITY,
                   "timeout_s": 10}, "scenarios": rows}, indent=1), encoding="utf-8")
    raw.with_suffix(".md").write_text(to_markdown(rows, str(raw)), encoding="utf-8")
    print(raw.with_suffix(".md").read_text())
    server.should_exit = True
    await serving


if __name__ == "__main__":
    asyncio.run(main())
