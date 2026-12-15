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

    policy_facts_path: str = "datasets/policies/facts.json"


@lru_cache
def get_settings() -> Settings:
    return Settings()
