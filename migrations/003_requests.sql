-- One row per request: triage and draft, alongside the per-call rows in llm_calls.
CREATE TABLE IF NOT EXISTS requests (
    request_id      text PRIMARY KEY,
    operation       text NOT NULL,          -- 'triage' or 'draft'
    status          text NOT NULL,          -- 'done', 'no_draft', 'error', 'ok'
    total_ms        double precision,
    first_token_ms  double precision,       -- NULL for triage
    first_delta_ms  double precision,       -- NULL for triage and no_draft
    created_at      timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS requests_created_at_idx ON requests (created_at);
