from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """All configuration comes from env / .env. No secrets in code."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql://triage:triage@localhost:5432/triage"

    gemini_api_key: str = ""
    gemini_model: str = "gemini-3.5-flash-lite"

    groq_api_key: str = ""
    groq_model: str = "openai/gpt-oss-20b"
    groq_judge_model: str = "openai/gpt-oss-120b"  # grades drafts; never the model that writes them
    groq_guard_model: str = "meta-llama/llama-prompt-guard-2-86m"
    groq_base_url: str = "https://api.groq.com/openai/v1"

    # Credentials are never configured here: boto3 takes them from the IAM role or profile.
    aws_region: str = "eu-central-1"
    bedrock_model_id: str = "eu.amazon.nova-2-lite-v1:0"
    bedrock_fake_backend: str = "sample"  # what answers behind bedrock-fake: sample (no network) | gemini | groq

    default_provider: str = "gemini"  # gemini | groq | bedrock | bedrock-fake | fake
    llm_timeout_s: float = 30.0

    # Routing: "provider:model,provider:model", the first one is used, the next ones are the fallback.
    # Empty = default_provider for everything. Example: TRIAGE_ROUTE=groq:openai/gpt-oss-20b,gemini:gemini-3.5-flash-lite
    triage_route: str = ""
    draft_route: str = ""

    # A self-hosted vLLM / SGLang server (docs/SELF_HOSTED.md); route name: self-hosted:<served model name>
    self_hosted_base_url: str = "http://vllm:8000/v1"
    self_hosted_api_key: str = "not-set"
    self_hosted_model: str = "gpt-oss-20b"

    # Backpressure (app/gate.py) and the longest time one request may take in total, retries and fallback included
    max_active: int = 32
    max_waiting: int = 64
    max_wait_s: float = 5.0
    request_deadline_s: float = 60.0

    context_window: int = 0  # tokens; 0 = what the model can take (app/context.py), smaller = cut threads earlier

    policy_facts_path: str = "datasets/policies/facts.json"


@lru_cache
def get_settings() -> Settings:
    return Settings()
