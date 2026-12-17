-- Report on LLM calls of live traffic, last 7 days (experiments have a run_id and are left out). Read only.
-- Run: docker compose exec -T db psql -U triage -d triage < sql/report.sql
-- cost_usd is CALCULATED from public prices (pricing/*.json); empty = no price is known for the model.

\echo '1. By day, operation and model'
SELECT created_at::date AS day, operation, provider, model,
       count(*) AS calls,
       count(*) FILTER (WHERE status = 'error') AS failed,
       count(*) FILTER (WHERE validation_status = 'invalid') AS rejected,
       sum(input_tokens) AS tokens_in, sum(output_tokens) AS tokens_out, sum(cached_tokens) AS cached,
       round(percentile_cont(0.5) WITHIN GROUP (ORDER BY latency_ms) FILTER (WHERE status = 'ok')) AS p50_ms,
       round(percentile_cont(0.95) WITHIN GROUP (ORDER BY latency_ms) FILTER (WHERE status = 'ok')) AS p95_ms,
       round(sum(cost_usd), 6) AS cost_usd
FROM llm_calls
WHERE created_at > now() - interval '7 days' AND run_id IS NULL
GROUP BY 1, 2, 3, 4
ORDER BY 1 DESC, 2, 5 DESC;

\echo '2. Why calls fail'
SELECT provider, model, error_type, count(*) AS calls, max(created_at) AS last_seen
FROM llm_calls
WHERE status = 'error' AND created_at > now() - interval '7 days' AND run_id IS NULL
GROUP BY 1, 2, 3
ORDER BY 4 DESC;

\echo '3. The most expensive tickets: all calls of one request, retries included'
SELECT request_id, count(*) AS calls, sum(input_tokens) AS tokens_in, sum(output_tokens) AS tokens_out,
       round(sum(cost_usd), 6) AS cost_usd, round(sum(latency_ms)) AS model_time_ms
FROM llm_calls
WHERE request_id IS NOT NULL AND created_at > now() - interval '7 days' AND run_id IS NULL
GROUP BY 1
ORDER BY sum(cost_usd) DESC NULLS LAST, sum(input_tokens) DESC NULLS LAST
LIMIT 10;
