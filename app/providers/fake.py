"""Deterministic in-process provider for tests and (later) load testing.
Never calls the network."""

import asyncio
import random
from collections.abc import AsyncIterator

from app.providers.base import LLMRequest, LLMResponse, RateLimitError, Usage


class FakeProvider:
    def __init__(
        self,
        name: str = "fake",
        model: str = "fake-1",
        reply: str = "ok",
        latency_s: float = 0.0,
        rate_limit_prob: float = 0.0,
        seed: int | None = None,
    ):
        self.name = name
        self.model = model
        self.reply = reply
        self.latency_s = latency_s
        self.rate_limit_prob = rate_limit_prob
        self._rng = random.Random(seed)
        self.calls: list[LLMRequest] = []

    async def generate(self, request: LLMRequest) -> LLMResponse:
        self.calls.append(request)
        if self.latency_s:
            await asyncio.sleep(self.latency_s)
        if self._rng.random() < self.rate_limit_prob:
            raise RateLimitError("fake 429", retry_after_s=1.0)
        prompt_chars = sum(len(m.content) for m in request.messages) + len(request.system or "")
        return LLMResponse(
            text=self.reply,
            usage=Usage(input_tokens=prompt_chars // 4, output_tokens=len(self.reply) // 4, cached_tokens=0),
            provider=self.name,
            model=self.model,
            latency_ms=self.latency_s * 1000,
        )

    async def stream(self, request: LLMRequest) -> AsyncIterator[str | LLMResponse]:
        resp = await self.generate(request)
        for i, word in enumerate(resp.text.split(" ")):
            yield (" " if i else "") + word
        yield resp
