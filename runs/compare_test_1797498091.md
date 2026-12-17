# Configurations on test

Judge: openai/gpt-oss-120b, judge-v3, not calibrated (D-025). Latency: one call, network and free-tier API included, waiting for rate limits excluded.

## Classification

| | Model | Prompt | macro-F1 | accuracy | field F1 | valid at first try | p50 / p95, ms | tokens in / out |
|---|---|---|---|---|---|---|---|---|
| A | gemini-3.5-flash-lite | triage-v2 | 0.984 | 0.986 | 0.958 | 72/72 | 1605 / 8186 | 674 / 67 |
| B | gemini-3.5-flash-lite | triage-short | 0.934 | 0.917 | 0.950 | 66/72 | 1083 / 6786 | 248 / 65 |
| C | gemini-3.1-flash-lite | triage-v2 | 0.984 | 0.986 | 0.967 | 72/72 | 2835 / 12746 | 674 / 71 |
| D | openai/gpt-oss-20b | triage-v2 | 0.960 | 0.944 | 0.975 | 72/72 | 1362 / 10819 | 1003 / 300 |
| E | qwen/qwen3.8-27b | triage-v2 | 0.970 | 0.972 | 0.870 | 72/72 | 1213 / 10634 | 681 / 51 |

## Drafts

| | Model | Prompt | drafts | rewritten | judge, of 7 | judge, common tickets | p50 / p95, ms | tokens in / out |
|---|---|---|---|---|---|---|---|---|
| A | gemini-3.5-flash-lite | draft-v3 | 14/14 | 1 | 5.64 | 5.17 (n=6) | 8898 / 25234 | 3920 / 105 |
| B | gemini-3.5-flash-lite | draft-v1 | 13/14 | 3 | 5.92 | 5.83 (n=6) | 5300 / 13122 | 4570 / 113 |
| C | gemini-3.1-flash-lite | draft-v3 | 14/14 | 1 | 5.93 | 5.17 (n=6) | 6075 / 15194 | 3994 / 154 |
| D | openai/gpt-oss-20b | draft-v3 | 7/14 | 3 | 6.00 | 5.83 (n=6) | 1341 / 3983 | 6049 / 1088 |
| E | qwen/qwen3.8-27b | draft-v3 | 13/14 | 2 | 5.92 | 5.33 (n=6) | 1273 / 6214 | 4496 / 204 |

Tokens: all calls for one ticket, retries and rejected drafts included.

Raw data: `runs/compare_test_1797498091.json`
