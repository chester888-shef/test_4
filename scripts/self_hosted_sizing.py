"""GPU memory and capacity for our own server. CALCULATED: no model was started. Sources are next to the numbers.

    weights      = sum over tensors of (parameters * bytes per parameter)
    KV per token = 2 (K and V) * kv_heads * head_dim * bytes * full-attention layers
    sequence     = KV per token * tokens + fixed state (sliding-window layers hold at most `window` tokens,
                   linear-attention layers hold one matrix of constant size)
    parallel     = (VRAM * utilisation - weights - runtime) / sequence

Run: python -m scripts.self_hosted_sizing → runs/self_hosted_sizing_<ts>.json and .md
"""

import glob
import json
import time
from pathlib import Path

GB = 1e9
# Parameters: config.json and the safetensors metadata on Hugging Face, read 2026-12-17.
MODELS = {
    "gpt-oss-20b": {
        "source": "https://huggingface.co/openai/gpt-oss-20b (6cee5e81)",
        "weights_gb": {"MXFP4 (as published)": 1_804_459_584 * 2 / GB + 19_110_297_600 * 4.25 / 8 / GB,
                       "BF16 (if unpacked)": 20_914_757_184 * 2 / GB},
        "kv_heads": 8, "head_dim": 64, "full_layers": 12, "window_layers": 12, "window": 128, "state_bytes": 0},
    "Qwen3.8-27B": {
        "source": "https://huggingface.co/Qwen/Qwen3.8-27B (37561816) and Qwen3.8-27B-FP8 (c3a462cc)",
        "weights_gb": {"BF16 (as published)": 27_781_427_952 * 2 / GB,
                       "FP8 (as published)": (3_082_220_272 * 2 + 24_699_207_680) / GB,
                       "4-bit (estimate)": (3_082_220_272 * 2 + 24_699_207_680 * 4.5 / 8) / GB},
        "kv_heads": 4, "head_dim": 256, "full_layers": 16, "window_layers": 0, "window": 0,
        "state_bytes": 48 * 48 * 128 * 128 * 4},  # 48 linear layers * 48 heads * 128 x 128, float32
}
GPUS = {"L4": 24, "A10G": 24, "L40S": 48, "H100": 80, "RTX PRO 6000": 96}
UTILISATION, RUNTIME_GB = 0.90, 2.0  # --gpu-memory-utilization; activations, CUDA graphs: our allowance, not measured

PEAK = {"tickets_per_day": 3000, "share_in_peak_hour": 0.20, "burst_in_peak_hour": 3.0,
        "why": "3000 letters in 10 working hours = 300 an hour; in the busiest hour twice that (20% of the day); "
               "inside that hour a burst of 3x the mean (after an outage everybody writes at once)"}
# Public benchmarks, NOT measured by us.
BENCH = {
    "gpt-oss-20b, H100": {"rps": 9.02, "at_concurrency": 32, "latency_s": 3.03, "in": 2000, "out": 200,
        "source": "https://docs.oracle.com/en-us/iaas/Content/generative-ai/benchmark-openai-gpt-oss-20b.htm, RAG scenario 1, read 2026-12-17"},
    "Qwen3.8-27B FP8, H100, vLLM": {"tok_s": 1831, "at_concurrency": 32},
    "Qwen3.8-27B FP8, RTX PRO 6000, vLLM": {"tok_s": 1050, "at_concurrency": 32},
    "Qwen3.8-27B FP8, L40S, vLLM": {"tok_s": 181, "at_concurrency": 8},
    "Qwen3.8-27B FP8, H100, vLLM, 8 at once": {"tok_s": 575, "at_concurrency": 8},
}
SPHERON = ("https://www.spheron.network/tools/llm-benchmarks/models/qwen3-8-27b/, measured by Spheron on 20-21 Nov 2026, read "
           "2026-12-17; the same prompt for every request, so the numbers are optimistic")


def sequence_bytes(m: dict, tokens: float, kv_bytes: int = 2) -> float:
    layer = 2 * m["kv_heads"] * m["head_dim"] * kv_bytes
    return layer * m["full_layers"] * tokens + layer * m["window_layers"] * min(tokens, m["window"]) + m["state_bytes"]


def main() -> None:
    path = max(glob.glob("runs/compare_test_*.json"), key=lambda p: int(Path(p).stem.rsplit("_", 1)[1]))
    configs = json.loads(Path(path).read_text())["configs"]
    calls = {"gpt-oss-20b": configs["D"], "Qwen3.8-27B": configs["E"]}
    rows, load = [], {}
    peak_tickets_s = PEAK["tickets_per_day"] * PEAK["share_in_peak_hour"] * PEAK["burst_in_peak_hour"] / 3600
    for name, m in MODELS.items():
        c = calls[name]
        drafts = [d for d in c["drafts"] if d["calls"]]
        draft_calls = [x for d in drafts for x in d["calls"]]
        totals = sorted(x["input_tokens"] + x["output_tokens"] for x in draft_calls)
        typical, longest = sum(totals) / len(totals), totals[-1]
        calls_per_ticket = len(c["triage_calls"]) / len(c["rows"]) + len(draft_calls) / len(drafts)
        out_tokens = (sum(x["output_tokens"] for x in c["triage_calls"]) / len(c["rows"])
                      + sum(x["output_tokens"] for x in draft_calls) / len(drafts))
        load[name] = {"tokens_typical_draft": typical, "tokens_longest_draft": longest, "calls_per_ticket": calls_per_ticket,
                      "output_tokens_per_ticket": out_tokens, "peak_tickets_per_s": peak_tickets_s,
                      "peak_calls_per_s": peak_tickets_s * calls_per_ticket, "peak_output_tokens_per_s": peak_tickets_s * out_tokens,
                      "sequence_mb": {"typical": sequence_bytes(m, typical) / 1e6, "longest": sequence_bytes(m, longest) / 1e6,
                                      "32k": sequence_bytes(m, 32_768) / 1e6}}
        for quant, gb in m["weights_gb"].items():
            fits = {}
            for gpu, vram in GPUS.items():
                free = vram * UTILISATION - gb - RUNTIME_GB
                fits[gpu] = {k: max(0, int(free * GB / sequence_bytes(m, t))) for k, t in (("typical", typical), ("longest", longest), ("32k", 32_768))}
            rows.append({"model": name, "weights": quant, "weights_gb": gb, "parallel": fits})
    scale = BENCH["Qwen3.8-27B FP8, L40S, vLLM"]["tok_s"] / BENCH["Qwen3.8-27B FP8, H100, vLLM, 8 at once"]["tok_s"]
    g, q = load["gpt-oss-20b"], load["Qwen3.8-27B"]
    h100 = BENCH["gpt-oss-20b, H100"]
    capacity = {
        "gpt-oss-20b on H100": {"can": h100["rps"], "unit": "calls/s", "need": g["peak_calls_per_s"], "basis": "public benchmark"},
        "gpt-oss-20b on L40S": {"can": h100["rps"] * scale, "unit": "calls/s", "need": g["peak_calls_per_s"],
            "basis": f"ESTIMATE: H100 benchmark * {scale:.2f}, the L40S / H100 ratio Spheron measured on Qwen at 8 requests at once"},
        **{f"Qwen3.8-27B on {gpu}": {"can": BENCH[f"Qwen3.8-27B FP8, {gpu}, vLLM"]["tok_s"], "unit": "output tokens/s",
            "need": q["peak_output_tokens_per_s"], "basis": "public benchmark"} for gpu in ("L40S", "RTX PRO 6000", "H100")}}
    for c in capacity.values():
        c["used_at_peak"] = c["need"] / c["can"]
        c["tickets_per_day_at_60pct_peak"] = PEAK["tickets_per_day"] * 0.6 / c["used_at_peak"]
        c["mean_use_over_month"] = c["used_at_peak"] * (PEAK["tickets_per_day"] / 86_400) / peak_tickets_s
    ts = int(time.time())
    result = {"kind": "CALCULATED, no model was started", "calculated_at_unix": ts, "tokens_source": path, "peak": PEAK, "load": load,
              "formula_inputs": MODELS, "utilisation": UTILISATION, "runtime_gb": RUNTIME_GB, "memory": rows,
              "benchmarks_not_ours": {**BENCH, "spheron_source": SPHERON}, "capacity": capacity}
    out = ["# Own server: memory and capacity", "", f"CALCULATED. Tokens: `{path}`. Peak: {peak_tickets_s:.2f} tickets/s.", "",
           "| Model | draft call, tokens mean / max | memory per call mean / max / 32k, MB | calls per ticket | peak calls/s | peak output tokens/s |", "|" + "---|" * 6]
    for n, l in load.items():
        s = l["sequence_mb"]
        out.append(f"| {n} | {l['tokens_typical_draft']:.0f} / {l['tokens_longest_draft']} | {s['typical']:.0f} / {s['longest']:.0f} / {s['32k']:.0f} | "
                   f"{l['calls_per_ticket']:.2f} | {l['peak_calls_per_s']:.2f} | {l['peak_output_tokens_per_s']:.0f} |")
    out += ["", "Calls that fit in memory at once (longest draft / 32k context); 0 = does not fit:", "",
            "| Model, weights | GB | " + " | ".join(f"{g} {v} GB" for g, v in GPUS.items()) + " |", "|" + "---|" * (2 + len(GPUS))]
    for r in rows:
        out.append(f"| {r['model']}, {r['weights']} | {r['weights_gb']:.1f} | " + " | ".join(
            f"{p['longest']} / {p['32k']}" for p in r["parallel"].values()) + " |")
    out += ["", "| Variant | one server can | we need at peak | used at peak | mean over the month | tickets a day at 60% peak use | basis |", "|" + "---|" * 7]
    for n, c in capacity.items():
        out.append(f"| {n} | {c['can']:.1f} {c['unit']} | {c['need']:.1f} | {c['used_at_peak']:.0%} | {c['mean_use_over_month']:.1%} | "
                   f"{c['tickets_per_day_at_60pct_peak']:,.0f} | {c['basis']} |")
    base = Path(f"runs/self_hosted_sizing_{ts}")
    base.with_suffix(".json").write_text(json.dumps(result, indent=1))
    base.with_suffix(".md").write_text("\n".join(out) + "\n")
    print("\n".join(out) + f"\n\nraw: {base}.json")


if __name__ == "__main__":
    main()
