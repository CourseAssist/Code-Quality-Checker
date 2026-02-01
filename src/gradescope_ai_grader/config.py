"""
Configuration management for the code quality checker.
"""

import os
from typing import Optional, Literal
from pathlib import Path
from dataclasses import dataclass, field


@dataclass
class CodeQualityConfig:
    """Configuration for the code quality checker.

    Can be initialized from:
    - Direct parameters
    - Environment variables
    - Configuration file
    """

    # AI Provider settings
    provider: Literal["azure", "openai"] = "azure"
    model_name: Optional[str] = None
    api_key: Optional[str] = None

    # Azure-specific settings
    azure_endpoint: Optional[str] = None
    azure_api_version: str = "2025-01-01-preview"

    # OpenAI-specific settings
    openai_api_key: Optional[str] = None

    # Evaluation settings
    max_points: float = 15.0
    language: str = "cpp"
    assignment_context: str = ""

    # Rubric settings
    rubric_path: Optional[str] = None
    rubric_content: Optional[str] = None

    # Advanced settings
    temperature: float = 0.1
    max_tokens: int = 4096
    timeout: int = 60

    @classmethod
    def from_env(cls, **overrides) -> "CodeQualityConfig":
        """Create configuration from environment variables.

        Environment variables:
        - GRADESCOPE_AI_PROVIDER: "azure" or "openai"
        - AZURE_AI_ENDPOINT: Azure OpenAI endpoint
        - AZURE_AI_API_KEY: Azure API key
        - AZURE_API_VERSION: Azure API version
        - OPENAI_API_KEY: OpenAI API key
        - MODEL_NAME: Model deployment name
        - CODE_QUALITY_MAX_POINTS: Maximum points for code quality
        """
        config = cls(
            provider=os.getenv("GRADESCOPE_AI_PROVIDER", "azure"),
            model_name=os.getenv("MODEL_NAME"),
            azure_endpoint=os.getenv("AZURE_AI_ENDPOINT"),
            azure_api_version=os.getenv("AZURE_API_VERSION", "2025-01-01-preview"),
            api_key=os.getenv("AZURE_AI_API_KEY"),
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            max_points=float(os.getenv("CODE_QUALITY_MAX_POINTS", "15.0")),
        )

        # Apply any overrides
        for key, value in overrides.items():
            if hasattr(config, key):
                setattr(config, key, value)

        return config

    def validate(self) -> None:
        """Validate the configuration."""
        errors = []

        if self.provider == "azure":
            if not self.azure_endpoint:
                errors.append("Azure endpoint is required (AZURE_AI_ENDPOINT)")
            if not self.api_key:
                errors.append("Azure API key is required (AZURE_AI_API_KEY)")
        elif self.provider == "openai":
            if not self.openai_api_key:
                errors.append("OpenAI API key is required (OPENAI_API_KEY)")

        if not self.model_name:
            errors.append("Model name is required (MODEL_NAME)")

        if self.max_points <= 0:
            errors.append("max_points must be positive")

        if errors:
            raise ValueError("Configuration errors:\n" + "\n".join(f"  - {e}" for e in errors))

    def get_rubric(self) -> str:
        """Get the rubric content."""
        if self.rubric_content:
            return self.rubric_content

        if self.rubric_path:
            path = Path(self.rubric_path)
            if path.exists():
                return path.read_text()
            raise FileNotFoundError(f"Rubric file not found: {self.rubric_path}")

        # Try to load default rubric for the language
        default_rubric = self._get_default_rubric()
        if default_rubric:
            return default_rubric

        raise ValueError("No rubric provided. Set rubric_path, rubric_content, or use a supported language.")

    def _get_default_rubric(self) -> Optional[str]:
        """Get the default rubric for the configured language."""
        # Look for built-in rubrics
        package_dir = Path(__file__).parent
        rubric_dir = package_dir / "rubrics"

        rubric_file = rubric_dir / f"{self.language}_rubric.md"
        if rubric_file.exists():
            return rubric_file.read_text()

        return None
