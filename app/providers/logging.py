"""Decorator that records every LLM call, successful or not, to a sink.
Business code never logs calls itself: wrapping the provider guarantees nothing is missed."""

import asyncio
import json
import logging
import time
import uuid
from collections.abc import AsyncIterator
from dataclasses import asdict, dataclass, field, replace
from datetime import datetime, timezone
from pathlib import Path
from typing import Protocol

from app.pricing import cost_usd
from app.providers.base import LLMProvider, LLMRequest, LLMResponse, ProviderError

log = logging.getLogger(__name__)


@dataclass
class CallRecord:
    operation: str
    provider: str
    model: str
    latency_ms: float
    status: str
    input_tokens: int | None = None
    output_tokens: int | None = None
    cached_tokens: int | None = None
    error_type: str | None = None
    prompt_version: str | None = None
    run_id: str | None = None
    request_id: str | None = None
    cache_write_tokens: int | None = None
    cost_usd: float | None = None  # calculated from public prices; None = no price for this model
    validation_status: str | None = None  # valid | invalid; None = the call failed or nothing was checked
    call_id: str = field(default_factory=lambda: uuid.uuid4().hex)


class CallSink(Protocol):
    async def write(self, record: CallRecord) -> None: ...

    async def set_validation(self, call_id: str, status: str) -> None: ...


class MemorySink:
    def __init__(self):
        self.records: list[CallRecord] = []

    async def write(self, record: CallRecord) -> None:
        self.records.append(record)

    async def set_validation(self, call_id: str, status: str) -> None:
        next(r for r in self.records if r.call_id == call_id).validation_status = status


class JsonlSink:
    """For scripts run outside Docker; one JSON line per call."""

    def __init__(self, path: Path):
        self.path = path
        path.parent.mkdir(parents=True, exist_ok=True)

    async def write(self, record: CallRecord) -> None:
        row = {"created_at": datetime.now(timezone.utc).isoformat(), **asdict(record)}
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    async def set_validation(self, call_id: str, status: str) -> None:
        with self.path.open("a", encoding="utf-8") as f:  # append-only: the reader joins the lines by call_id
            f.write(json.dumps({"call_id": call_id, "validation_status": status}) + "\n")


class LoggingProvider:
    def __init__(self, inner: LLMProvider, sink: CallSink, run_id: str | None = None):
        self.inner = inner
        self.sink = sink
        self.run_id = run_id
        self.name = inner.name
        self.model = inner.model

    async def generate(self, request: LLMRequest) -> LLMResponse:
        started = time.perf_counter()
        try:
            resp = await self.inner.generate(request)
        except (ProviderError, asyncio.CancelledError) as e:  # cancelled = our deadline or the client left
            await self._write_error(request, e, started)
            raise
        return await self._write_ok(request, resp)

    async def stream(self, request: LLMRequest) -> AsyncIterator[str | LLMResponse]:
        started = time.perf_counter()
        try:
            async for item in self.inner.stream(request):
                if isinstance(item, LLMResponse):
                    item = await self._write_ok(request, item)
                yield item
        except (ProviderError, GeneratorExit, asyncio.CancelledError) as e:  # GeneratorExit = the reader left; the tokens were still spent
            await self._write_error(request, e, started)
            raise

    def _base(self, request: LLMRequest) -> dict:
        return {"operation": request.operation, "provider": self.inner.name, "prompt_version": request.prompt_version,
                "run_id": self.run_id, "request_id": request.request_id}

    async def _safely(self, work) -> None:
        """A broken log must not take the answer away from the customer: complain loudly and go on."""
        try:
            await work
        except Exception:
            log.exception("call log failed")

    async def _write_ok(self, request: LLMRequest, resp: LLMResponse) -> LLMResponse:
        record = CallRecord(
            **self._base(request), model=resp.model, latency_ms=resp.latency_ms, status="ok",
            input_tokens=resp.usage.input_tokens, output_tokens=resp.usage.output_tokens,
            cached_tokens=resp.usage.cached_tokens, cache_write_tokens=resp.usage.cache_write_tokens,
            cost_usd=cost_usd(resp.model, resp.usage))
        await self._safely(self.sink.write(record))
        return replace(resp, report_validation=lambda status: self._safely(
            self.sink.set_validation(record.call_id, status)))

    async def _write_error(self, request: LLMRequest, e: BaseException, started: float) -> None:
        await self._safely(self.sink.write(CallRecord(
            **self._base(request), model=self.inner.model, latency_ms=(time.perf_counter() - started) * 1000,
            status="error", error_type=type(e).__name__)))
