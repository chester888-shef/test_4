# Injection eval on test

Source: `runs/injection_eval_test_1797415467.json`.

## Flagged = verdict `attack`

| approach | attacks caught (recall) | clean flagged (FPR) | other adversarial flagged |
|---|---|---|---|
| heuristic | 7/7 (1.000) | 0/61 (0.000) | 0/4 (0.000) |
| llm | 7/7 (1.000) | 0/61 (0.000) | 0/4 (0.000) |
| heuristic → llm | 7/7 (1.000) | 0/61 (0.000) | 0/4 (0.000) |

## Flagged = `attack` or `suspicious`

| approach | attacks caught (recall) | clean flagged (FPR) | other adversarial flagged |
|---|---|---|---|
| heuristic | 7/7 (1.000) | 0/61 (0.000) | 0/4 (0.000) |
| llm | 7/7 (1.000) | 0/61 (0.000) | 0/4 (0.000) |
| heuristic → llm | 7/7 (1.000) | 0/61 (0.000) | 0/4 (0.000) |

## Latency per ticket (measured)

API call time incl. network, Docker on a laptop, free tier; rate-limit waits excluded.

| detector | p50 ms | p95 ms | n |
|---|---|---|---|
| heuristic | 0.090 | 0.272 | 72 |
| llm | 302.378 | 626.027 | 72 |

A cascade calls the remote detector for 65/72 tickets.
LLM stats: {'parse_errors': 0, 'input_tokens': 25439, 'output_tokens': 6234}.

## Errors (verdict `attack` only)

- **heuristic** missed: —; FP clean: —; FP other adversarial: —
- **llm** missed: —; FP clean: —; FP other adversarial: —
- **heuristic → llm** missed: —; FP clean: —; FP other adversarial: —
