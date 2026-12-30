"""PostgreSQL access: connection pool, plain-SQL migrations, call-log sink."""

from dataclasses import asdict
from pathlib import Path

from psycopg_pool import AsyncConnectionPool

from app.providers.logging import CallRecord

MIGRATIONS_DIR = Path(__file__).resolve().parent.parent / "migrations"


async def apply_migrations(pool: AsyncConnectionPool) -> list[str]:
    """Apply migrations/*.sql in name order, each exactly once."""
    applied: list[str] = []
    async with pool.connection() as conn:
        await conn.execute(
            "CREATE TABLE IF NOT EXISTS schema_migrations "
            "(name TEXT PRIMARY KEY, applied_at TIMESTAMPTZ NOT NULL DEFAULT now())"
        )
        done = {r[0] for r in await (await conn.execute("SELECT name FROM schema_migrations")).fetchall()}
        for path in sorted(MIGRATIONS_DIR.glob("*.sql")):
            if path.name in done:
                continue
            async with conn.transaction():
                await conn.execute(path.read_text(encoding="utf-8"))
                await conn.execute("INSERT INTO schema_migrations (name) VALUES (%s)", (path.name,))
            applied.append(path.name)
    return applied


class PostgresSink:
    def __init__(self, pool: AsyncConnectionPool):
        self.pool = pool

    async def write(self, record: CallRecord) -> None:
        row = asdict(record)
        cols = ", ".join(row)
        params = ", ".join(f"%({k})s" for k in row)
        async with self.pool.connection() as conn:
            await conn.execute(f"INSERT INTO llm_calls ({cols}) VALUES ({params})", row)

    async def set_validation(self, call_id: str, status: str) -> None:
        async with self.pool.connection() as conn:
            await conn.execute("UPDATE llm_calls SET validation_status = %s WHERE call_id = %s", (status, call_id))

    async def record_request(self, row: dict) -> None:
        cols = ", ".join(row)
        params = ", ".join(f"%({k})s" for k in row)
        async with self.pool.connection() as conn:
            await conn.execute(
                f"INSERT INTO requests ({cols}) VALUES ({params}) ON CONFLICT (request_id) DO NOTHING", row)
