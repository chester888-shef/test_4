-- call_id: lets the validation result reach the row of its call; cache writes are billed separately on Bedrock.
ALTER TABLE llm_calls ADD COLUMN IF NOT EXISTS call_id TEXT;
ALTER TABLE llm_calls ADD COLUMN IF NOT EXISTS cache_write_tokens INTEGER;
CREATE UNIQUE INDEX IF NOT EXISTS llm_calls_call_id_idx ON llm_calls (call_id);
