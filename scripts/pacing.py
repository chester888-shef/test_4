"""Client-side pacing for free-tier experiments (not used by the service itself)."""

import asyncio
import time

from app.providers.base import ProviderError, RateLimitError


class QuotaExhausted(Exception):
    pass


class Paced:
    """Wraps a provider: spaces requests out, waits on short 429s / outages, gives up on a daily limit."""

    def __init__(self, inner, min_interval_s: float = 0.3):
        self.inner, self.name, self.model, self._last = inner, inner.name, inner.model, 0.0
        self.min_interval_s = min_interval_s

    async def generate(self, request):
        for attempt in range(8):
            wait = self.min_interval_s - (time.monotonic() - self._last)
            if wait > 0:
                await asyncio.sleep(wait)
            self._last = time.monotonic()
            try:
                return await self.inner.generate(request)
            except RateLimitError as e:
                if (e.retry_after_s or 0) > 90:
                    raise QuotaExhausted(f"retry after {e.retry_after_s:.0f} s") from e
                await asyncio.sleep((e.retry_after_s or 2 * (attempt + 1)) + 0.5)
            except ProviderError as e:
                if not e.retryable:
                    raise
                await asyncio.sleep(2 * (attempt + 1))
        raise QuotaExhausted("8 failed tries in a row")

    async def stream(self, request):
        """Only paces: a started stream cannot be repeated here, the caller decides what to do."""
        await asyncio.sleep(max(0.0, self.min_interval_s - (time.monotonic() - self._last)))
        self._last = time.monotonic()
        async for item in self.inner.stream(request):
            yield item
