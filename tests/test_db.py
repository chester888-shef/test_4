"""Integration test against real Postgres (runs inside docker compose). Skipped if DB is unreachable."""

import os

import pytest
from psycopg_pool import AsyncConnectionPool

from app.db import PostgresSink, apply_migrations
from app.providers.logging import CallRecord

DB_URL = os.getenv("DATABASE_URL", "postgresql://triage:triage@localhost:5432/triage")


@pytest.fixture
async def pool():
    p = AsyncConnectionPool(DB_URL, min_size=1, max_size=2, open=False)
    try:
        await p.open(wait=True, timeout=3)
    except Exception:
        pytest.skip("Postgres not reachable")
    yield p
    await p.close()


async def test_migrations_idempotent_and_sink_writes(pool):
    await apply_migrations(pool)
    assert await apply_migrations(pool) == []  # second run applies nothing

    rec = CallRecord(operation="test", provider="fake", model="fake-1", latency_ms=1.5, status="ok",
                     input_tokens=10, output_tokens=2, cached_tokens=None, run_id="pytest-db")
    sink = PostgresSink(pool)
    await sink.write(rec)
    await sink.set_validation(rec.call_id, "invalid")
    async with pool.connection() as conn:
        row = await (await conn.execute(
            "SELECT provider, input_tokens, cached_tokens, validation_status FROM llm_calls WHERE run_id='pytest-db' "
            "ORDER BY id DESC LIMIT 1")).fetchone()
        await conn.execute("DELETE FROM llm_calls WHERE run_id='pytest-db'")
    assert row == ("fake", 10, None, "invalid")
