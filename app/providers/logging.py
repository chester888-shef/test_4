"""Decorator that records every LLM call, successful or not, to a sink.
Business code never logs calls itself: wrapping the provider guarantees nothing is missed."""

import json
import time
from collections.abc import AsyncIterator
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Protocol

from app.providers.base import LLMProvider, LLMRequest, LLMResponse, ProviderError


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


class CallSink(Protocol):
    async def write(self, record: CallRecord) -> None: ...


class MemorySink:
    def __init__(self):
        self.records: list[CallRecord] = []

    async def write(self, record: CallRecord) -> None:
        self.records.append(record)


class JsonlSink:
    """For scripts run outside Docker; one JSON line per call."""

    def __init__(self, path: Path):
        self.path = path
        path.parent.mkdir(parents=True, exist_ok=True)

    async def write(self, record: CallRecord) -> None:
        row = {"created_at": datetime.now(timezone.utc).isoformat(), **asdict(record)}
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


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
        except ProviderError as e:
            await self._write_error(request, e, started)
            raise
        await self._write_ok(request, resp)
        return resp

    async def stream(self, request: LLMRequest) -> AsyncIterator[str | LLMResponse]:
        started = time.perf_counter()
        try:
            async for item in self.inner.stream(request):
                if isinstance(item, LLMResponse):
                    await self._write_ok(request, item)
                yield item
        except (ProviderError, GeneratorExit) as e:  # GeneratorExit = the reader left; the tokens were still spent
            await self._write_error(request, e, started)
            raise

    def _base(self, request: LLMRequest) -> dict:
        return {"operation": request.operation, "provider": self.inner.name, "prompt_version": request.prompt_version,
                "run_id": self.run_id, "request_id": request.request_id}

    async def _write_ok(self, request: LLMRequest, resp: LLMResponse) -> None:
        await self.sink.write(CallRecord(
            **self._base(request), model=resp.model, latency_ms=resp.latency_ms, status="ok",
            input_tokens=resp.usage.input_tokens, output_tokens=resp.usage.output_tokens,
            cached_tokens=resp.usage.cached_tokens))

    async def _write_error(self, request: LLMRequest, e: BaseException, started: float) -> None:
        await self.sink.write(CallRecord(
            **self._base(request), model=self.inner.model, latency_ms=(time.perf_counter() - started) * 1000,
            status="error", error_type=type(e).__name__))
