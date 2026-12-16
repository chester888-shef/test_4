# Long context: strategies

Source: `runs/context_eval_1797422718.json`. Model gemini-3.5-flash-lite.

## History, budget 8k (12 threads)

| strategy | history tokens, median | category | order_id | amount | product | input tokens, mean | latency p50 ms |
|---|---|---|---|---|---|---|---|
| full history (no limit) | 1587 | 12/12 | 12/12 | 12/12 | 10/12 | 5193 | 4631 |
| 1 sliding window | 1587 | 12/12 | 12/12 | 12/12 | 10/12 | 3620 | 4021 |
| 2 dedup + summary | 442 | 12/12 | 12/12 | 12/12 | 10/12 | 1258 | 3310 |
| 3 retrieval | 442 | 12/12 | 12/12 | 12/12 | 10/12 | 1258 | 3310 |

## History, budget stress (12 threads)

| strategy | history tokens, median | category | order_id | amount | product | input tokens, mean | latency p50 ms |
|---|---|---|---|---|---|---|---|
| 1 sliding window | 379 | 12/12 | 11/12 | 9/12 | 7/12 | 940 | 4622 |
| 2 dedup + summary | 373 | 12/12 | 12/12 | 10/12 | 9/12 | 1049 | 4437 |
| 3 retrieval | 400 | 12/12 | 12/12 | 12/12 | 9/12 | 1090 | 4169 |

Summary calls: 27, tokens in/out [9415, 4040].

## Policy for an 8K draft budget (30 tickets with key points)

Facts 2735 tokens, handbook 51215 tokens.

| strategy | sections named in key points that made it in |
|---|---|
| facts, from the top | 1.00 (mean of 30 tickets) |
| facts, retrieval | 1.00 (mean of 30 tickets) |
| handbook, retrieval | 0.60 (mean of 30 tickets) |
