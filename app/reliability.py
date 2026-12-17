import random
import time
from collections.abc import AsyncIterator, Awaitable, Callable
from contextlib import contextmanager

import anyio

from app.providers.base import (CircuitOpenError, LLMProvider, LLMRequest, LLMResponse, ProviderError,
                                ProviderTimeoutError)

CLOSED, OPEN, HALF_OPEN = "closed", "open", "half_open"


class RetryingProvider:
    def __init__(self, inner: LLMProvider, max_tries: int = 3, base_s: float = 0.5, cap_s: float = 8.0,
                 sleep: Callable[[float], Awaitable[None]] = anyio.sleep, rng: random.Random | None = None):
        self.inner, self.name, self.model = inner, inner.name, inner.model
        self.max_tries, self.base_s, self.cap_s = max_tries, base_s, cap_s
        self._sleep, self._rng = sleep, rng or random.Random()

    async def generate(self, request: LLMRequest) -> LLMResponse:
        for attempt in range(self.max_tries):
            try:
                return await self.inner.generate(request)
            except ProviderError as e:
                await self._wait_or_raise(e, attempt)
        raise AssertionError("unreachable")

    async def stream(self, request: LLMRequest) -> AsyncIterator[str | LLMResponse]:
        for attempt in range(self.max_tries):
            started = False
            try:
                async for item in self.inner.stream(request):
                    started = True
                    yield item
                return
            except ProviderError as e:
                if started:  # the caller already has a part of this answer: only it can decide to start over
                    raise
                await self._wait_or_raise(e, attempt)

    async def _wait_or_raise(self, e: ProviderError, attempt: int) -> None:
        wait = self._rng.uniform(0, min(self.cap_s, self.base_s * 2 ** attempt))
        told = getattr(e, "retry_after_s", None) or 0.0
        # "come back in 14 minutes" is useless for a waiting customer: give up, let the fallback work
        # a timeout already took llm_timeout_s; two more would eat the whole deadline before the fallback gets a chance
        if not e.retryable or isinstance(e, ProviderTimeoutError) or attempt == self.max_tries - 1 or told > self.cap_s:
            raise e
        await self._sleep(told + wait)


class CircuitBreaker:
    """Like the fuse in an apartment: after too many failures it cuts the line, and later carefully tries again.

    States:
        CLOSED     normal work, calls go through
        OPEN       the provider is considered down, calls are refused at once
        HALF_OPEN  the pause is over, exactly ONE trial call is on its way; everybody else is still refused

    Attributes you work with (already created in __init__):
        self.state      CLOSED | OPEN | HALF_OPEN
        self.failures   failures in a row
        self.opened_at  self.clock() at the moment the breaker opened
        self.threshold  how many failures in a row open it
        self.pause_s    how long it stays open before a trial
        self.clock()    current time in seconds (tests pass a fake clock, so no real waiting)
    """

    def __init__(self, threshold: int = 5, pause_s: float = 30.0, clock: Callable[[], float] = time.monotonic):
        self.threshold, self.pause_s, self.clock = threshold, pause_s, clock
        self.state, self.failures, self.opened_at = CLOSED, 0, 0.0

    def allow(self) -> bool:
        if self.state == CLOSED:
            return True 
        tm = self.clock() - self.opened_at
        if self.state == OPEN and self.pause_s <= tm:
            self.state = HALF_OPEN
            return True
        return False     



    def on_success(self) -> None:
        self.state = CLOSED
        self.failures = 0
        

    def on_failure(self) -> None:
        self.failures += 1
        if self.failures >= self.threshold or self.state == HALF_OPEN:
            self.state = OPEN
            self.opened_at = self.clock()


class BreakerProvider:
    def __init__(self, inner: LLMProvider, breaker: CircuitBreaker | None = None):
        self.inner, self.name, self.model = inner, inner.name, inner.model
        self.breaker = breaker or CircuitBreaker()

    @contextmanager
    def _guarded(self):
        if not self.breaker.allow():
            raise CircuitOpenError(f"{self.name}: circuit is open")
        try:
            yield
        except ProviderError as e:
            self.breaker.on_failure() if e.retryable else self.breaker.on_success()
            raise
        except GeneratorExit:  # the reader stopped listening: the provider itself was fine
            self.breaker.on_success()
            raise
        except BaseException:  # cancelled or a bug: an unfinished trial call must not block the breaker for ever
            if self.breaker.state == HALF_OPEN:
                self.breaker.on_failure()
            raise
        self.breaker.on_success()

    async def generate(self, request: LLMRequest) -> LLMResponse:
        with self._guarded():
            return await self.inner.generate(request)

    async def stream(self, request: LLMRequest) -> AsyncIterator[str | LLMResponse]:
        with self._guarded():
            async for item in self.inner.stream(request):
                yield item


def reliable(provider: LLMProvider) -> LLMProvider:
    return RetryingProvider(BreakerProvider(provider))
