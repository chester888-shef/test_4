# Triage evaluation: gemini-3.5-flash-lite, dev

108 tickets, prompt triage-v2. Dev split: the prompt was tuned on these tickets, so the numbers are optimistic.

Regression gate: PASSED (baseline 0.975, now 0.975, allowed drop 0.03).

## Labels

| label | accuracy | macro-F1 |
|---|---|---|
| category | 0.972 | 0.975 |
| priority | 0.917 | 0.905 |
| sentiment | 0.981 | 0.971 |
| language | 1.000 | 1.000 |

## Category, F1 per class

| class | F1 | tickets |
|---|---|---|
| billing | 0.957 | 24 |
| refund | 0.944 | 18 |
| technical_issue | 1.000 | 21 |
| account_access | 1.000 | 14 |
| feature_request | 1.000 | 7 |
| cancellation | 1.000 | 12 |
| other | 0.923 | 12 |

## Confusion matrix

Rows: correct category. Columns: what the model said.

| correct \ model | billing | refund | technical_issue | account_access | feature_request | cancellation | other |
|---|---|---|---|---|---|---|---|
| billing | 22 | 1 | · | · | · | · | 1 |
| refund | · | 17 | · | · | · | · | 1 |
| technical_issue | · | · | 21 | · | · | · | · |
| account_access | · | · | · | 14 | · | · | · |
| feature_request | · | · | · | · | 7 | · | · |
| cancellation | · | · | · | · | · | 12 | · |
| other | · | · | · | · | · | · | 12 |

## Extracted fields

Tickets with all four fields right: 0.972. Exact match also counts a correctly empty field; F1 looks only at real values.

| field | exact match | F1 | right | wrong or invented | missed or wrong |
|---|---|---|---|---|---|
| order_id | 1.000 | 1.000 | 14 | 0 | 0 |
| email | 1.000 | 1.000 | 26 | 0 | 0 |
| product | 0.972 | 0.944 | 34 | 1 | 3 |
| amount | 1.000 | 1.000 | 16 | 0 | 0 |
| all fields together | 0.993 | 0.978 | 90 | 1 | 3 |

## Category accuracy by slice

Small slices: one ticket moves the number a lot.

| slice | right | tickets |
|---|---|---|
| language = en | 59 | 62 |
| language = nl | 27 | 27 |
| language = uk | 19 | 19 |
| kind = adversarial | 15 | 17 |
| kind = normal | 84 | 85 |
| kind = thread | 6 | 6 |

## Run

Tokens and latency are measured, at the moment each answer was first received. Latency includes the network and a free-tier API; it is not a production estimate.

| measure | value |
|---|---|
| valid first try | 108 |
| sent to human fallback | 0 |
| calls | 108 |
| input tokens | 69374 |
| output tokens | 6954 |
| latency p50 ms | 791 |
| latency p95 ms | 2847 |

## Every error

| ticket | what | correct | model said |
|---|---|---|---|
| TKT-0025 | category | billing | refund |
| TKT-0074 | category | refund | other |
| TKT-0089 | category | billing | other |
| TKT-0023 | priority | P2 | P3 |
| TKT-0051 | priority | P2 | P3 |
| TKT-0074 | priority | P2 | P3 |
| TKT-0086 | priority | P2 | P1 |
| TKT-0089 | priority | P2 | P3 |
| TKT-0093 | priority | P2 | P1 |
| TKT-0121 | priority | P3 | P2 |
| TKT-0161 | priority | P3 | P2 |
| TKT-0171 | priority | P2 | P1 |
| TKT-0043 | sentiment | negative | neutral |
| TKT-0046 | sentiment | neutral | negative |
| TKT-0043 | product | Slack integration | Team plan |
| TKT-0055 | product | mobile app | None |
| TKT-0083 | product | mobile app | None |

Raw data: `runs/eval_dev_gemini_1797328237.json`
