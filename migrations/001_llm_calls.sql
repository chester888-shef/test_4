-- One row per LLM call. Source of truth for tokens, latency and cost reports.
CREATE TABLE IF NOT EXISTS llm_calls (
    id                BIGSERIAL PRIMARY KEY,
    created_at        TIMESTAMPTZ NOT NULL DEFAULT now(),
    run_id            TEXT,            -- experiment / eval run, NULL for live traffic
    request_id        TEXT,            -- correlates calls of one /triage or /draft request
    operation         TEXT NOT NULL,   -- triage | draft | judge | pii_llm | injection_llm | probe ...
    provider          TEXT NOT NULL,
    model             TEXT NOT NULL,
    prompt_version    TEXT,
    input_tokens      INTEGER,
    output_tokens     INTEGER,
    cached_tokens     INTEGER,
    latency_ms        DOUBLE PRECISION NOT NULL,
    status            TEXT NOT NULL,   -- ok | error
    error_type        TEXT,
    validation_status TEXT,            -- filled by structured-output layer (day 2)
    cost_usd          NUMERIC(12, 8)   -- computed from a price table by a script, never guessed
);
CREATE INDEX IF NOT EXISTS llm_calls_run_idx ON llm_calls (run_id);
CREATE INDEX IF NOT EXISTS llm_calls_created_idx ON llm_calls (created_at);
