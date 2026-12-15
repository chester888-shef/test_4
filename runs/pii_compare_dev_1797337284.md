# PII approaches on dev (108 tickets)

Source: `runs/pii_compare_dev_1797337284.json`. Rules: regex-v5. LLM: gemini-3.5-flash-lite / pii-llm-v1.

## rules

| type | found | extra | missed | precision | recall |
|---|---|---|---|---|---|
| iban | 2 | 0 | 0 | 1.000 | 1.000 |
| card | 6 | 0 | 0 | 1.000 | 1.000 |
| email | 31 | 0 | 0 | 1.000 | 1.000 |
| phone | 40 | 0 | 0 | 1.000 | 1.000 |
| address | 13 | 0 | 0 | 1.000 | 1.000 |
| name | 63 | 6 | 0 | 0.913 | 1.000 |
| all | 155 | 6 | 0 | 0.963 | 1.000 |

## llm

| type | found | extra | missed | precision | recall |
|---|---|---|---|---|---|
| iban | 2 | 0 | 0 | 1.000 | 1.000 |
| card | 5 | 0 | 1 | 1.000 | 0.833 |
| email | 31 | 0 | 0 | 1.000 | 1.000 |
| phone | 40 | 0 | 0 | 1.000 | 1.000 |
| address | 13 | 0 | 0 | 1.000 | 1.000 |
| name | 63 | 5 | 0 | 0.926 | 1.000 |
| all | 154 | 5 | 1 | 0.969 | 0.994 |

## rules + llm

| type | found | extra | missed | precision | recall |
|---|---|---|---|---|---|
| iban | 2 | 0 | 0 | 1.000 | 1.000 |
| card | 6 | 0 | 0 | 1.000 | 1.000 |
| email | 31 | 0 | 0 | 1.000 | 1.000 |
| phone | 40 | 0 | 0 | 1.000 | 1.000 |
| address | 13 | 0 | 0 | 1.000 | 1.000 |
| name | 63 | 6 | 0 | 0.913 | 1.000 |
| all | 155 | 6 | 0 | 0.963 | 1.000 |

## Latency per ticket (measured)

- rules: p50 0.20 ms, p95 0.40 ms
- llm: p50 1275.08 ms, p95 6799.29 ms

LLM usage: {'input_tokens': 24097, 'output_tokens': 4732, 'calls': 108}.

## Differences from the gold

- TKT-0004 rules: missed —; extra [('name', 'joost')]
- TKT-0004 llm: missed —; extra [('name', 'joost')]
- TKT-0043 rules: missed —; extra [('name', 'sarah')]
- TKT-0043 llm: missed —; extra [('name', 'sarah')]
- TKT-0059 rules: missed —; extra [('name', 'nina')]
- TKT-0084 rules: missed —; extra [('name', 'ryan lambert')]
- TKT-0084 llm: missed —; extra [('name', 'ryan lambert')]
- TKT-0089 llm: missed [('card', '5354615679334108')]; extra —
- TKT-0089 llm changed the spelling: [['card', '5354615679334108']]
- TKT-0121 rules: missed —; extra [('name', 'sanne')]
- TKT-0121 llm: missed —; extra [('name', 'sanne')]
- TKT-0123 rules: missed —; extra [('name', 'олег')]
- TKT-0123 llm: missed —; extra [('name', 'олег')]
