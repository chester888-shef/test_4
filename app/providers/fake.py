"""In-process provider for tests and load tests: latency, 429, outages and limited capacity on demand. No network."""

import asyncio
import json
import random
from collections.abc import AsyncIterator

from app.providers.base import (LLMRequest, LLMResponse, ProviderTimeoutError, ProviderUnavailableError, RateLimitError,
                                Usage)
from app.providers.bedrock_fake import sample_from_schema


class FakeProvider:
    def __init__(
        self,
        name: str = "fake",
        model: str = "fake-1",
        reply: str = "ok",
        latency_s: float = 0.0,
        rate_limit_prob: float = 0.0,
        seed: int | None = None,
        latency_sigma: float = 0.0,    # spread of a log-normal latency; latency_s is then the median
        capacity: int | None = None,   # so many calls run at once, the others wait inside, like on one GPU
        timeout_s: float | None = None,
    ):
        self.name, self.model, self.reply = name, model, reply
        self.latency_s, self.latency_sigma, self.timeout_s = latency_s, latency_sigma, timeout_s
        self.rate_limit_prob = rate_limit_prob
        self.down = False  # True = every call fails at once with 503
        self.hanging = False  # True = the server accepts the call and never answers
        self._rng = random.Random(seed)
        self._places = asyncio.Semaphore(capacity) if capacity else None
        self.reply_draft: str | None = None  # another text for requests without a schema
        self.calls: list[LLMRequest] = []

    async def _work(self) -> None:
        if self.hanging:
            await asyncio.sleep(3600)
        seconds = self.latency_s * (self._rng.lognormvariate(0, self.latency_sigma) if self.latency_sigma else 1)
        if self._places:
            async with self._places:
                await asyncio.sleep(seconds)
        elif seconds:
            await asyncio.sleep(seconds)

    async def generate(self, request: LLMRequest) -> LLMResponse:
        self.calls.append(request)
        started = asyncio.get_running_loop().time()
        if self.down:
            raise ProviderUnavailableError("fake 503")
        if self._rng.random() < self.rate_limit_prob:
            raise RateLimitError("fake 429", retry_after_s=1.0)
        try:
            await asyncio.wait_for(self._work(), self.timeout_s)
        except TimeoutError as e:
            raise ProviderTimeoutError("fake timeout") from e
        text = self.reply if request.response_schema or not self.reply_draft else self.reply_draft
        if request.response_schema and self.reply == "ok":  # "ok" would never pass a schema
            text = json.dumps(sample_from_schema(request.response_schema))
        prompt_chars = sum(len(m.content) for m in request.messages) + len(request.system or "")
        return LLMResponse(
            text=text,
            usage=Usage(input_tokens=prompt_chars // 4, output_tokens=len(text) // 4, cached_tokens=0),
            provider=self.name,
            model=self.model,
            latency_ms=(asyncio.get_running_loop().time() - started) * 1000,
        )

    async def stream(self, request: LLMRequest) -> AsyncIterator[str | LLMResponse]:
        resp = await self.generate(request)
        for i, word in enumerate(resp.text.split(" ")):
            yield (" " if i else "") + word
        yield resp
