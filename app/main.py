import asyncio
import json
import logging
import time
import uuid
from contextlib import asynccontextmanager
from dataclasses import asdict, dataclass
from datetime import datetime
from typing import Literal

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from psycopg_pool import AsyncConnectionPool
from pydantic import BaseModel, Field

from app.config import Settings, get_settings
from app.db import PostgresSink, apply_migrations
from app.context import fit_thread, limits_for
from app.draft import INSTRUCTIONS, draft
from app.gate import Gate, GatedStream, Overloaded
from app.guardrails.input import InputRejected
from app.guardrails.output import load_policy
from app.providers import build_step, parse_route, reasoning_room
from app.providers.base import ContextOverflowError, LLMProvider
from app.providers.logging import CallSink, LoggingProvider
from app.reliability import reliable
from app.tokens import local_tokens
from app.triage import SYSTEM, SafeTicket, make_safe, triage_safe

log = logging.getLogger(__name__)


@dataclass
class Routes:
    triage: list[LLMProvider]
    draft: list[LLMProvider]


def build_routes(settings: Settings, sink: CallSink) -> Routes:
    keys = {"gemini": settings.gemini_api_key, "groq": settings.groq_api_key}
    if settings.default_provider in keys:
        default = [(n, None) for n in sorted((n for n, k in keys.items() if k), key=lambda n: n != settings.default_provider)]
    else:
        default = [(settings.default_provider, None)]
    built: dict[tuple, LLMProvider] = {}

    def route(configured: str) -> list[LLMProvider]:
        steps = [s for s in parse_route(configured) if keys.get(s[0], "no key needed")] or default
        for s in steps:
            if s not in built:
                built[s] = reliable(LoggingProvider(build_step(*s, settings), sink))
        return [built[s] for s in steps]

    return Routes(route(settings.triage_route), route(settings.draft_route))


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    pool = AsyncConnectionPool(settings.database_url, min_size=1, max_size=10, open=False)
    await pool.open(wait=True, timeout=30)
    await apply_migrations(pool)
    app.state.pool = pool
    sink = PostgresSink(pool)
    app.state.routes = build_routes(settings, sink)
    app.state.sink = sink
    app.state.gate = Gate(settings.max_active, settings.max_waiting, settings.max_wait_s)
    app.state.deadline_s = settings.request_deadline_s
    yield
    await pool.close()


app = FastAPI(title="Triage Assistant", lifespan=lifespan)


@app.get("/health")
async def health():
    try:
        async with app.state.pool.connection() as conn:
            await conn.execute("SELECT 1")
    except Exception as e:
        return JSONResponse({"status": "degraded", "db": type(e).__name__}, status_code=503)
    return {"status": "ok", "db": "ok"}


class NoProvider(Exception):
    pass


@app.exception_handler(NoProvider)
async def no_provider(request, e: NoProvider):
    return JSONResponse({"error": "no_provider", "hint": "Set GEMINI_API_KEY or GROQ_API_KEY in .env, or run the "
                         "emulation without keys: DEFAULT_PROVIDER=bedrock-fake"}, status_code=503)


def routes() -> Routes:
    if not app.state.routes.triage or not app.state.routes.draft:
        raise NoProvider
    return app.state.routes


@app.exception_handler(Overloaded)
async def overloaded(request, e: Overloaded):
    return JSONResponse({"error": "overloaded", "reason": e.reason}, status_code=503, headers={"Retry-After": "5"})


@app.exception_handler(TimeoutError)
async def too_slow(request, e: TimeoutError):
    return JSONResponse({"error": "deadline_exceeded"}, status_code=504)


class MessageIn(BaseModel):
    role: Literal["customer", "agent"] = "customer"
    body: str
    sent_at: datetime | None = None
    content_type: Literal["text/plain", "text/html"] = "text/plain"


class TicketIn(BaseModel):
    subject: str | None = None
    messages: list[MessageIn] = Field(min_length=1, max_length=200)


@app.exception_handler(InputRejected)
async def input_rejected(request, e: InputRejected):
    return JSONResponse({"error": e.code}, status_code=413 if e.code == "too_large" else 422)


@app.exception_handler(ContextOverflowError)
async def too_long(request, e: ContextOverflowError):
    return JSONResponse({"error": "too_large", "hint": "the current message alone does not fit the model"}, status_code=413)


def safe_ticket(ticket: TicketIn, provider: LLMProvider, system: str, policy: str, output: int) -> SafeTicket:
    limits = limits_for(provider.model, get_settings().context_window)
    room = output + reasoning_room(provider.model)
    return make_safe(ticket.subject, [m.model_dump() for m in ticket.messages],
                     lambda lines: fit_thread(lines, limits, local_tokens, system, policy, room))


@app.post("/triage")
async def post_triage(ticket: TicketIn):
    available = routes()
    safe = safe_ticket(ticket, available.triage[0], SYSTEM, "", 1024)
    async with app.state.gate, asyncio.timeout(app.state.deadline_s):
        t0 = time.perf_counter()
        request_id = uuid.uuid4().hex[:12]
        result = await triage_safe(safe, available.triage, request_id)
    body = asdict(result)
    attempts = body.pop("attempts")
    last = attempts[-1]
    body["llm"] = {"provider": last["provider"], "model": last["model"], "attempts": len(attempts)}
    total_ms = round((time.perf_counter() - t0) * 1000, 1)
    attempts_ms = [None if a["latency_ms"] is None else round(a["latency_ms"], 1) for a in attempts]
    body["timing"] = {"total_ms": total_ms, "attempts_ms": attempts_ms}
    try:
        await app.state.sink.record_request({
            "request_id": request_id, "operation": "triage", "status": "done",
            "total_ms": total_ms, "first_token_ms": None, "first_delta_ms": None,
        })
    except Exception:
        log.exception("request log failed")
    return body


@app.post("/draft")
async def post_draft(ticket: TicketIn):
    available = routes()
    policy = load_policy(get_settings().policy_facts_path)
    safe = safe_ticket(ticket, available.draft[0], INSTRUCTIONS, policy.text, 800)
    await app.state.gate.enter()

    async def events():
        ends = time.monotonic() + app.state.deadline_s
        started = time.perf_counter()
        steps = draft(safe, available.draft, policy, triage_providers=available.triage)
        request_id = None
        while True:
            try:
                event = await asyncio.wait_for(anext(steps), max(0.0, ends - time.monotonic()))
            except StopAsyncIteration:
                return
            except TimeoutError:
                event = {"type": "no_draft", "reason": ["deadline exceeded"]}
            yield f"event: {event['type']}\ndata: {json.dumps(event, ensure_ascii=False)}\n\n"
            if event["type"] == "triage":
                request_id = event["request_id"]
            elif event["type"] == "done":
                try:
                    await app.state.sink.record_request({
                        "request_id": request_id, "operation": "draft", "status": "done",
                        "total_ms": event["timing"]["total_ms"],
                        "first_token_ms": event["timing"]["first_token_ms"],
                        "first_delta_ms": event["timing"]["first_delta_ms"],
                    })
                except Exception:
                    log.exception("request log failed")
            elif event["type"] == "no_draft":
                try:
                    await app.state.sink.record_request({
                        "request_id": request_id, "operation": "draft", "status": "no_draft",
                        "total_ms": round((time.perf_counter() - started) * 1000, 1),
                    })
                except Exception:
                    log.exception("request log failed")
                return

    return GatedStream(app.state.gate, events(), media_type="text/event-stream", headers={"Cache-Control": "no-cache"})
