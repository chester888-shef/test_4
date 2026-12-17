"""Tests never call a real model: whatever .env says, there are no keys here."""

import os

os.environ.update(GEMINI_API_KEY="", GROQ_API_KEY="", DEFAULT_PROVIDER="gemini", TRIAGE_ROUTE="", DRAFT_ROUTE="")
