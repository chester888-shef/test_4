# Own server: memory and capacity

CALCULATED. Tokens: `runs/compare_test_1797498091.json`. Peak: 0.50 tickets/s.

| Model | draft call, tokens mean / max | memory per call mean / max / 32k, MB | calls per ticket | peak calls/s | peak output tokens/s |
|---|---|---|---|---|---|
| gpt-oss-20b | 4164 / 5019 | 105 / 126 / 808 | 2.71 | 1.36 | 694 |
| Qwen3.8-27B | 3871 / 4545 | 405 / 449 / 2298 | 2.21 | 1.11 | 128 |

Calls that fit in memory at once (longest draft / 32k context); 0 = does not fit:

| Model, weights | GB | L4 24 GB | A10G 24 GB | L40S 48 GB | H100 80 GB | RTX PRO 6000 96 GB |
|---|---|---|---|---|---|---|
| gpt-oss-20b, MXFP4 (as published) | 13.8 | 46 / 7 | 46 / 7 | 216 / 33 | 444 / 69 | 558 / 87 |
| gpt-oss-20b, BF16 (if unpacked) | 41.8 | 0 / 0 | 0 / 0 | 0 / 0 | 222 / 34 | 336 / 52 |
| Qwen3.8-27B, BF16 (as published) | 55.6 | 0 / 0 | 0 / 0 | 0 / 0 | 32 / 6 | 64 / 12 |
| Qwen3.8-27B, FP8 (as published) | 30.9 | 0 / 0 | 0 / 0 | 23 / 4 | 87 / 17 | 119 / 23 |
| Qwen3.8-27B, 4-bit (estimate) | 20.1 | 0 / 0 | 0 / 0 | 47 / 9 | 111 / 21 | 143 / 27 |

| Variant | one server can | we need at peak | used at peak | mean over the month | tickets a day at 60% peak use | basis |
|---|---|---|---|---|---|---|
| gpt-oss-20b on H100 | 9.0 calls/s | 1.4 | 15% | 1.0% | 11,963 | public benchmark |
| gpt-oss-20b on L40S | 2.8 calls/s | 1.4 | 48% | 3.3% | 3,766 | ESTIMATE: H100 benchmark * 0.31, the L40S / H100 ratio Spheron measured on Qwen at 8 requests at once |
| Qwen3.8-27B on L40S | 181.0 output tokens/s | 127.8 | 71% | 4.9% | 2,549 | public benchmark |
| Qwen3.8-27B on RTX PRO 6000 | 1050.0 output tokens/s | 127.8 | 12% | 0.8% | 14,785 | public benchmark |
| Qwen3.8-27B on H100 | 1831.0 output tokens/s | 127.8 | 7% | 0.5% | 25,782 | public benchmark |
