"""
OpenAI provider implementation.
"""

from typing import Type, TypeVar, Optional
from pydantic import BaseModel

from .base import AIProvider

T = TypeVar("T", bound=BaseModel)


class OpenAIProvider(AIProvider):
    """OpenAI provider for code evaluation."""

    def __init__(
        self,
        api_key: str,
        model_name: str = "gpt-5-mini",
        temperature: float = 0.1,
        max_tokens: int = 4096,
        timeout: int = 60,
    ):
        """Initialize the OpenAI provider.

        Args:
            api_key: OpenAI API key
            model_name: Model name (e.g., "gpt-4o", "gpt-4-turbo")
            temperature: Sampling temperature (lower = more deterministic)
            max_tokens: Maximum tokens in response
            timeout: Request timeout in seconds
        """
        self.api_key = api_key
        self.model_name = model_name
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.timeout = timeout
        self._client: Optional["OpenAI"] = None

    @property
    def client(self):
        """Lazy initialization of the OpenAI client."""
        if self._client is None:
            from openai import OpenAI

            self._client = OpenAI(
                api_key=self.api_key,
                timeout=self.timeout,
            )
        return self._client

    def evaluate(
        self,
        system_prompt: str,
        user_prompt: str,
        response_model: Type[T],
    ) -> T:
        """Evaluate code using OpenAI with structured output.

        Args:
            system_prompt: System instructions for the AI
            user_prompt: User message with code to evaluate
            response_model: Pydantic model for structured output

        Returns:
            Parsed response matching the response_model schema
        """
        response = self.client.beta.chat.completions.parse(
            model=self.model_name,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            response_format=response_model,
            temperature=self.temperature,
            max_tokens=self.max_tokens,
        )

        parsed = response.choices[0].message.parsed
        if parsed is None:
            raise ValueError("Failed to parse AI response into structured format")

        return parsed

    def is_available(self) -> bool:
        """Check if OpenAI is properly configured."""
        try:
            _ = self.client
            return bool(self.api_key and self.model_name)
        except Exception:
            return False
