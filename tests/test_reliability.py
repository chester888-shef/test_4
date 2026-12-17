import asyncio
import random

import pytest

from app.providers.base import (BadRequestError, CircuitOpenError, LLMRequest, LLMResponse, Message,
                                ProviderTimeoutError, ProviderUnavailableError, RateLimitError, Usage)
from app.reliability import CLOSED, HALF_OPEN, OPEN, BreakerProvider, CircuitBreaker, RetryingProvider

REQ = LLMRequest(messages=[Message("user", "hi")])


class Scripted:
    name = model = "p"

    def __init__(self, *script):
        self.script, self.calls = list(script), 0

    async def generate(self, request):
        self.calls += 1
        item = self.script.pop(0) if self.script else "ok"
        if isinstance(item, BaseException):
            raise item
        return LLMResponse(item, Usage(1, 1), "p", "p", 1.0)


class Sleeps(list):
    async def __call__(self, s):
        self.append(s)


class Clock:
    now = 1000.0

    def __call__(self):
        return self.now


# ---------- retry ----------

async def test_backoff_grows_has_jitter_and_a_cap():
    p, sleeps = Scripted(*[ProviderUnavailableError("x")] * 9), Sleeps()
    with pytest.raises(ProviderUnavailableError):
        await RetryingProvider(p, max_tries=8, base_s=1, cap_s=8, sleep=sleeps, rng=random.Random(1)).generate(REQ)
    assert p.calls == 8 and len(sleeps) == 7
    assert all(0 <= s <= min(8, 2 ** i) for i, s in enumerate(sleeps)) and len(set(sleeps)) == 7


async def test_retry_after_is_respected_but_a_long_one_gives_up():
    sleeps = Sleeps()
    await RetryingProvider(Scripted(RateLimitError("x", retry_after_s=3)), sleep=sleeps).generate(REQ)
    assert sleeps[0] >= 3
    p = Scripted(RateLimitError("daily quota", retry_after_s=864))
    with pytest.raises(RateLimitError):
        await RetryingProvider(p, sleep=sleeps).generate(REQ)
    assert p.calls == 1


async def test_our_own_mistake_is_not_retried():
    p = Scripted(BadRequestError("x"))
    with pytest.raises(BadRequestError):
        await RetryingProvider(p, sleep=Sleeps()).generate(REQ)
    assert p.calls == 1


# ---------- YOUR PART: the state machine ----------

def test_breaker_opens_after_threshold_failures_in_a_row():
    b = CircuitBreaker(threshold=3, clock=Clock())
    for _ in range(2):
        assert b.allow()
        b.on_failure()
    assert b.state == CLOSED and b.allow()
    b.on_failure()
    assert b.state == OPEN and not b.allow()


def test_breaker_success_resets_the_counter():
    b = CircuitBreaker(threshold=2, clock=Clock())
    b.on_failure()
    b.on_success()
    b.on_failure()
    assert b.state == CLOSED and b.allow()


def test_breaker_lets_one_trial_call_through_after_the_pause():
    clock = Clock()
    b = CircuitBreaker(threshold=1, pause_s=30, clock=clock)
    b.on_failure()
    clock.now += 29
    assert not b.allow()
    clock.now += 1
    assert b.allow() and b.state == HALF_OPEN
    assert not b.allow()  # the second caller waits for the result of the trial


def test_breaker_trial_success_closes():
    clock = Clock()
    b = CircuitBreaker(threshold=1, pause_s=30, clock=clock)
    b.on_failure()
    clock.now += 30
    b.allow()
    b.on_success()
    assert b.state == CLOSED and b.allow() and b.failures == 0


def test_breaker_trial_failure_opens_again_for_a_full_pause():
    clock = Clock()
    b = CircuitBreaker(threshold=5, pause_s=30, clock=clock)
    for _ in range(5):
        b.on_failure()
    clock.now += 30
    assert b.allow()
    b.on_failure()
    assert b.state == OPEN
    clock.now += 29
    assert not b.allow()


# ---------- breaker connected to a provider (needs your part) ----------

async def test_breaker_stops_calls_to_a_dead_provider():
    p = Scripted(*[ProviderUnavailableError("down")] * 100)
    chain = RetryingProvider(BreakerProvider(p, CircuitBreaker(threshold=4, clock=Clock())), sleep=Sleeps())
    errors = []
    for _ in range(10):
        with pytest.raises((ProviderUnavailableError, CircuitOpenError)) as e:
            await chain.generate(REQ)
        errors.append(type(e.value).__name__)
    assert p.calls == 4 and errors[-1] == "CircuitOpenError"


async def test_breaker_ignores_our_own_mistakes():
    p = Scripted(*[BadRequestError("bad")] * 10)
    b = CircuitBreaker(threshold=2, clock=Clock())
    for _ in range(10):
        with pytest.raises(BadRequestError):
            await BreakerProvider(p, b).generate(REQ)
    assert p.calls == 10 and b.state == CLOSED


async def test_breaker_cancelled_trial_does_not_block_for_ever():
    clock = Clock()
    b = CircuitBreaker(threshold=1, pause_s=30, clock=clock)
    b.on_failure()
    clock.now += 30
    with pytest.raises(asyncio.CancelledError):
        await BreakerProvider(Scripted(asyncio.CancelledError()), b).generate(REQ)
    clock.now += 30
    assert b.allow()


async def test_timeout_is_not_repeated_so_that_the_fallback_gets_its_turn():
    p = Scripted(ProviderTimeoutError("30 s"), "late")
    with pytest.raises(ProviderTimeoutError):
        await RetryingProvider(p, sleep=Sleeps()).generate(REQ)
    assert p.calls == 1
