"""Factory for creating LLM providers."""

from __future__ import annotations

from core.config import get_settings
from core.llm.base import BaseLLMProvider
from core.llm.gemini import GeminiLLMProvider


def get_llm_provider() -> BaseLLMProvider:
    """
    Get the configured LLM provider instance.
    Currently returns GeminiLLMProvider, but can be extended based on configuration.
    """
    settings = get_settings()
    if settings.app_env == "testing":
        from core.llm.mock import MockLLMProvider

        return MockLLMProvider()
    return GeminiLLMProvider()
