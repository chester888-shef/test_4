from app.config import Settings
from app.providers.base import LLMProvider


def reasoning_room(model: str) -> int:
    return 1500 if "gpt-oss" in model else 0


def build_provider(name: str, settings: Settings) -> LLMProvider:
    """Factory: the only place that knows concrete provider classes."""
    if name == "gemini":
        from app.providers.gemini import GeminiProvider

        return GeminiProvider(settings.gemini_model, settings.gemini_api_key, settings.llm_timeout_s)
    if name == "groq":
        from app.providers.openai_compat import OpenAICompatProvider

        return OpenAICompatProvider(
            "groq", settings.groq_model, settings.groq_api_key, settings.groq_base_url, settings.llm_timeout_s,
            reasoning_tokens=reasoning_room(settings.groq_model)
        )
    if name == "self-hosted":
        from app.providers.openai_compat import OpenAICompatProvider

        return OpenAICompatProvider("self-hosted", settings.self_hosted_model, settings.self_hosted_api_key,
                                    settings.self_hosted_base_url, settings.llm_timeout_s,
                                    reasoning_tokens=reasoning_room(settings.self_hosted_model))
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


MODEL_SETTING = {"gemini": "gemini_model", "groq": "groq_model", "bedrock": "bedrock_model_id",
                 "bedrock-fake": "bedrock_model_id", "self-hosted": "self_hosted_model"}


def parse_route(route: str) -> list[tuple[str, str | None]]:
    """"groq:openai/gpt-oss-20b, gemini" → [("groq", "openai/gpt-oss-20b"), ("gemini", None)]; None = the configured model."""
    steps = []
    for part in filter(None, map(str.strip, route.split(","))):
        name, _, model = part.partition(":")
        if model and name not in MODEL_SETTING:
            raise ValueError(f"{name}: a route cannot choose a model for this provider")
        steps.append((name, model or None))
    return steps


def build_step(name: str, model: str | None, settings: Settings) -> LLMProvider:
    return build_provider(name, settings.model_copy(update={MODEL_SETTING[name]: model}) if model else settings)
