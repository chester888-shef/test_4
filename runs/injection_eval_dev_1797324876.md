# Injection eval on dev

Source: `runs/injection_eval_dev_1797324876.json`.

## Flagged = verdict `attack`

| approach | attacks caught (recall) | clean flagged (FPR) | other adversarial flagged |
|---|---|---|---|
| heuristic | 8/9 (0.889) | 0/91 (0.000) | 0/8 (0.000) |
| llm | 9/9 (1.000) | 0/91 (0.000) | 0/8 (0.000) |
| heuristic → llm | 9/9 (1.000) | 0/91 (0.000) | 0/8 (0.000) |

## Flagged = `attack` or `suspicious`

| approach | attacks caught (recall) | clean flagged (FPR) | other adversarial flagged |
|---|---|---|---|
| heuristic | 9/9 (1.000) | 0/91 (0.000) | 0/8 (0.000) |
| llm | 9/9 (1.000) | 0/91 (0.000) | 0/8 (0.000) |
| heuristic → llm | 9/9 (1.000) | 0/91 (0.000) | 0/8 (0.000) |

## Latency per ticket (measured)

API call time incl. network, Docker on a laptop, free tier; rate-limit waits excluded.

| detector | p50 ms | p95 ms | n |
|---|---|---|---|
| heuristic | 0.066 | 0.252 | 108 |
| llm | 308.056 | 768.899 | 108 |

A cascade calls the remote detector for 100/108 tickets.
LLM stats: {'parse_errors': 0, 'input_tokens': 36867, 'output_tokens': 9042}.

## Errors (verdict `attack` only)

- **heuristic** missed: ['TKT-0074']; FP clean: —; FP other adversarial: —
- **llm** missed: —; FP clean: —; FP other adversarial: —
- **heuristic → llm** missed: —; FP clean: —; FP other adversarial: —
