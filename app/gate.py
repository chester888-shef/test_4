"""Backpressure: how many tickets are worked on at once, how many may wait, and for how long.

Without it every request is accepted, all of them become slow together and time out together. With it the service does
what it can in time and tells the others at once "come back in a few seconds" (503 + Retry-After)."""

import asyncio

from starlette.responses import StreamingResponse


class Overloaded(Exception):
    def __init__(self, reason: str):
        super().__init__(reason)
        self.reason = reason  # queue_full | waited_too_long


class Gate:
    def __init__(self, max_active: int, max_waiting: int, max_wait_s: float):
        self.max_active, self.max_waiting, self.max_wait_s = max_active, max_waiting, max_wait_s
        self._free = asyncio.Semaphore(max_active)
        self.active = self.waiting = 0
        self.peak_active = self.peak_waiting = 0  # for the load test and monitoring

    async def enter(self) -> None:
        if self._free.locked():
            if self.waiting >= self.max_waiting:
                raise Overloaded("queue_full")
            self.waiting += 1
            self.peak_waiting = max(self.peak_waiting, self.waiting)
            try:
                await asyncio.wait_for(self._free.acquire(), self.max_wait_s)
            except TimeoutError:
                raise Overloaded("waited_too_long") from None
            finally:
                self.waiting -= 1
        else:
            await self._free.acquire()
        self.active += 1
        self.peak_active = max(self.peak_active, self.active)

    def leave(self) -> None:
        self.active -= 1
        self._free.release()

    async def __aenter__(self) -> "Gate":
        await self.enter()
        return self

    async def __aexit__(self, *exc) -> None:
        self.leave()


class GatedStream(StreamingResponse):
    """Keeps the place until the stream is over, also when the reader leaves before the first byte (a generator that
    was never started would not run its own `finally`)."""

    def __init__(self, gate: Gate, content, **kwargs):
        super().__init__(content, **kwargs)
        self.gate = gate

    async def __call__(self, scope, receive, send) -> None:
        try:
            await super().__call__(scope, receive, send)
        finally:
            self.gate.leave()
