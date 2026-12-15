import json
from contextlib import asynccontextmanager
from dataclasses import asdict
from datetime import datetime
from typing import Literal

from fastapi import FastAPI
from fastapi.responses import JSONResponse, StreamingResponse
from psycopg_pool import AsyncConnectionPool
from pydantic import BaseModel, Field

from app.config import Settings, get_settings
from app.db import PostgresSink, apply_migrations
from app.draft import draft
from app.guardrails.input import InputRejected
from app.guardrails.output import load_policy
from app.providers import build_provider
from app.providers.base import LLMProvider
from app.providers.logging import CallSink, LoggingProvider
from app.reliability import reliable
from app.triage import make_safe, triage


def build_providers(settings: Settings, sink: CallSink) -> list[LLMProvider]:
    """Default provider first, the others as fallback. A provider without a key is left out."""
    if settings.default_provider in ("fake", "bedrock-fake"):  # emulations stay alone: no silent real calls
        names = [settings.default_provider]
    else:
        keys = {"gemini": settings.gemini_api_key, "groq": settings.groq_api_key}
        names = sorted((n for n, k in keys.items() if k), key=lambda n: n != settings.default_provider)
        if settings.default_provider == "bedrock":
            names = ["bedrock", *names]
    return [reliable(LoggingProvider(build_provider(n, settings), sink)) for n in names]


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    pool = AsyncConnectionPool(settings.database_url, min_size=1, max_size=10, open=False)
    await pool.open(wait=True, timeout=30)
    await apply_migrations(pool)
    app.state.pool = pool
    app.state.providers = build_providers(settings, PostgresSink(pool))
    yield
    await pool.close()


app = FastAPI(title="Triage Assistant", lifespan=lifespan)


@app.get("/health")
async def health():
    try:
        async with app.state.pool.connection() as conn:
            await conn.execute("SELECT 1")
    except Exception as e:  # health must report, not crash
        return JSONResponse({"status": "degraded", "db": type(e).__name__}, status_code=503)
    return {"status": "ok", "db": "ok"}


class NoProvider(Exception):
    pass


@app.exception_handler(NoProvider)
async def no_provider(request, e: NoProvider):
    return JSONResponse({"error": "no_provider", "hint": "Set GEMINI_API_KEY or GROQ_API_KEY in .env, or run the "
                         "emulation without keys: DEFAULT_PROVIDER=bedrock-fake"}, status_code=503)


def providers() -> list[LLMProvider]:
    if not app.state.providers:  # never switch to the emulation silently: its answers would look real
        raise NoProvider
    return app.state.providers


class MessageIn(BaseModel):
    role: Literal["customer", "agent"] = "customer"
    body: str
    sent_at: datetime | None = None  # lets the draft see whether a period of the policy is over
    content_type: Literal["text/plain", "text/html"] = "text/plain"


class TicketIn(BaseModel):
    subject: str | None = None
    messages: list[MessageIn] = Field(min_length=1, max_length=200)


@app.exception_handler(InputRejected)
async def input_rejected(request, e: InputRejected):
    return JSONResponse({"error": e.code}, status_code=413 if e.code == "too_large" else 422)


@app.post("/triage")
async def post_triage(ticket: TicketIn):
    result = await triage(ticket.subject, [m.model_dump() for m in ticket.messages], providers())
    body = asdict(result)
    attempts = body.pop("attempts")
    last = attempts[-1]
    body["llm"] = {"provider": last["provider"], "model": last["model"], "attempts": len(attempts)}
    return body


@app.post("/draft")
async def post_draft(ticket: TicketIn):
    """Server-sent events, see app/draft.py. Bad input is rejected before the stream starts, with a normal HTTP error."""
    available = providers()
    safe = make_safe(ticket.subject, [m.model_dump() for m in ticket.messages])
    policy = load_policy(get_settings().policy_facts_path)

    async def events():
        async for event in draft(safe, available, policy):
            yield f"event: {event['type']}\ndata: {json.dumps(event, ensure_ascii=False)}\n\n"

    return StreamingResponse(events(), media_type="text/event-stream", headers={"Cache-Control": "no-cache"})
