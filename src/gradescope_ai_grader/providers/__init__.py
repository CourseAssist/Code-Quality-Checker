"""
AI Provider abstractions for code quality evaluation.
"""

from .base import AIProvider
from .azure import AzureOpenAIProvider
from .openai_provider import OpenAIProvider

__all__ = ["AIProvider", "AzureOpenAIProvider", "OpenAIProvider"]


def get_provider(provider_name: str, **kwargs) -> AIProvider:
    """Factory function to get the appropriate AI provider.

    Args:
        provider_name: "azure" or "openai"
        **kwargs: Provider-specific configuration

    Returns:
        Configured AIProvider instance
    """
    providers = {
        "azure": AzureOpenAIProvider,
        "openai": OpenAIProvider,
    }

    if provider_name not in providers:
        raise ValueError(f"Unknown provider: {provider_name}. Available: {list(providers.keys())}")

    return providers[provider_name](**kwargs)
