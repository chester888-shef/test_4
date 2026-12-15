from app.config import Settings
from app.providers.base import LLMProvider


def build_provider(name: str, settings: Settings) -> LLMProvider:
    """Factory: the only place that knows concrete provider classes."""
    if name == "gemini":
        from app.providers.gemini import GeminiProvider

        return GeminiProvider(settings.gemini_model, settings.gemini_api_key, settings.llm_timeout_s)
    if name == "groq":
        from app.providers.openai_compat import OpenAICompatProvider

        return OpenAICompatProvider(
            "groq", settings.groq_model, settings.groq_api_key, settings.groq_base_url, settings.llm_timeout_s
        )
    if name in ("prompt_guard", "judge"):
        from app.providers.openai_compat import OpenAICompatProvider

        return OpenAICompatProvider(
            "groq", settings.groq_judge_model if name == "judge" else settings.groq_guard_model, settings.groq_api_key, settings.groq_base_url, settings.llm_timeout_s
        )
    if name == "bedrock":
        from app.providers.bedrock import BedrockProvider, make_client

        return BedrockProvider(settings.bedrock_model_id, make_client(settings.aws_region, settings.llm_timeout_s))
    if name == "bedrock-fake":
        from app.providers.bedrock import BedrockProvider
        from app.providers.bedrock_fake import FakeBedrockClient

        backend = settings.bedrock_fake_backend
        client = FakeBedrockClient(None if backend == "sample" else build_provider(backend, settings))
        # its own name, so logs and reports can never show the emulation as real Bedrock
        return BedrockProvider(settings.bedrock_model_id, client, name="bedrock-fake")
    if name == "fake":
        from app.providers.fake import FakeProvider

        return FakeProvider()
    raise ValueError(f"Unknown provider: {name}")
