"""Cost of the long-thread strategies per 1000 threads. CALCULATED: measured tokens of runs/context_eval_*.json * the paid
Gemini price (pricing/free_apis.json). Summary calls are added to strategy 2; embeddings of strategy 3 are NOT included
(their tokens were not logged). Run: python -m scripts.strategy_cost"""

import glob
import json
from statistics import mean

from app.pricing import price_of

run = max(glob.glob("runs/context_eval_*.json"))
data = json.load(open(run))
p, history = price_of(data["model"]), data["history"]
summary = sum(t * p[k] for t, k in zip(history["summarizer_tokens"], ("input", "output"))) / 1e6
print(f"{run}, {data['model']}, $ per 1000 threads")
for setting in dict.fromkeys(r["setting"] for r in history["rows"]):
    for strategy in dict.fromkeys(r["strategy"] for r in history["rows"] if r["setting"] == setting):
        rows = [r for r in history["rows"] if (r["setting"], r["strategy"]) == (setting, strategy)]
        usd = mean(r["input_tokens"] * p["input"] + r["output_tokens"] * p["output"] for r in rows) / 1e6
        extra = summary / len(rows) if strategy.startswith("2") and setting != "8k" else 0  # on 8k nothing needed a summary
        print(f"{setting:7} {strategy:26} classification {usd * 1000:.2f}  summaries {extra * 1000:.2f}  total {(usd + extra) * 1000:.2f}")
