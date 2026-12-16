"""Count tokens BEFORE a call. Every model cuts text into tokens its own way, so each provider gets its own counter.

- Gemini: the provider's own count_tokens API (free, one HTTP call). It does not accept the system instruction
  separately, so the system text is counted as one more piece of content.
- Groq gpt-oss: the model's own tokenizer, o200k_harmony, locally, plus the overhead of its chat template.
- Bedrock: the CountTokens API; on the emulator only an estimate (see docs/BEDROCK.md).
- "chars / 4": the folk rule, kept only to show how wrong it is (scripts/token_check.py).
"""

from functools import lru_cache

import tiktoken

from app.providers.base import LLMRequest

HARMONY_PER_MESSAGE = 4  # role markers of the gpt-oss chat template
GPT_OSS_FIXED = 66  # hidden system preamble of the template: billed - counted was exactly 66 on all 50 requests (D-027)
GEMINI_FIXED = 1  # billed - count_tokens was exactly 1 on all 108 requests (D-027)


def chars_div_4(request: LLMRequest) -> int:
    return (len(request.system or "") + sum(len(m.content) for m in request.messages)) // 4


@lru_cache
def _harmony():
    return tiktoken.get_encoding("o200k_harmony")


def gpt_oss_tokens(request: LLMRequest) -> int:
    texts = ([request.system] if request.system else []) + [m.content for m in request.messages]
    return GPT_OSS_FIXED + sum(len(_harmony().encode(t, disallowed_special=())) + HARMONY_PER_MESSAGE for t in texts)


async def gemini_tokens(client, model: str, request: LLMRequest) -> int:
    texts = ([request.system] if request.system else []) + [m.content for m in request.messages]
    resp = await client.aio.models.count_tokens(model=model, contents=texts)
    return resp.total_tokens + GEMINI_FIXED
