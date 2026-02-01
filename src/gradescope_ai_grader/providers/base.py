"""
Base class for AI providers.
"""

from abc import ABC, abstractmethod
from typing import Type, TypeVar
from pydantic import BaseModel

T = TypeVar("T", bound=BaseModel)


class AIProvider(ABC):
    """Abstract base class for AI providers."""

    @abstractmethod
    def evaluate(
        self,
        system_prompt: str,
        user_prompt: str,
        response_model: Type[T],
    ) -> T:
        """Evaluate code using the AI model.

        Args:
            system_prompt: System instructions for the AI
            user_prompt: User message with code to evaluate
            response_model: Pydantic model for structured output

        Returns:
            Parsed response matching the response_model schema
        """
        pass

    @abstractmethod
    def is_available(self) -> bool:
        """Check if the provider is properly configured and available."""
        pass
