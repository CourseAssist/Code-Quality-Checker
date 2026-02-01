"""Tests for configuration management."""

import os
import pytest
from gradescope_ai_grader.config import CodeQualityConfig


class TestCodeQualityConfig:
    """Tests for CodeQualityConfig."""

    def test_default_values(self):
        """Test default configuration values."""
        config = CodeQualityConfig()
        assert config.provider == "azure"
        assert config.max_points == 15.0
        assert config.language == "cpp"
        assert config.temperature == 0.1

    def test_from_env(self, monkeypatch):
        """Test loading configuration from environment."""
        monkeypatch.setenv("GRADESCOPE_AI_PROVIDER", "openai")
        monkeypatch.setenv("MODEL_NAME", "gpt-5-mini")
        monkeypatch.setenv("OPENAI_API_KEY", "test-key")
        monkeypatch.setenv("CODE_QUALITY_MAX_POINTS", "20.0")

        config = CodeQualityConfig.from_env()
        assert config.provider == "openai"
        assert config.model_name == "gpt-5-mini"
        assert config.max_points == 20.0

    def test_from_env_with_overrides(self, monkeypatch):
        """Test that overrides take precedence over env vars."""
        monkeypatch.setenv("CODE_QUALITY_MAX_POINTS", "20.0")

        config = CodeQualityConfig.from_env(max_points=10.0)
        assert config.max_points == 10.0

    def test_validate_missing_endpoint(self):
        """Test validation fails with missing Azure endpoint."""
        config = CodeQualityConfig(
            provider="azure",
            api_key="test-key",
            model_name="gpt-5-mini",
            azure_endpoint=None,
        )
        with pytest.raises(ValueError, match="Azure endpoint is required"):
            config.validate()

    def test_validate_missing_api_key(self):
        """Test validation fails with missing API key."""
        config = CodeQualityConfig(
            provider="azure",
            azure_endpoint="https://test.openai.azure.com/",
            model_name="gpt-5-mini",
            api_key=None,
        )
        with pytest.raises(ValueError, match="Azure API key is required"):
            config.validate()

    def test_validate_missing_model(self):
        """Test validation fails with missing model name."""
        config = CodeQualityConfig(
            provider="azure",
            azure_endpoint="https://test.openai.azure.com/",
            api_key="test-key",
            model_name=None,
        )
        with pytest.raises(ValueError, match="Model name is required"):
            config.validate()

    def test_validate_success(self):
        """Test validation passes with all required fields."""
        config = CodeQualityConfig(
            provider="azure",
            azure_endpoint="https://test.openai.azure.com/",
            api_key="test-key",
            model_name="gpt-5-mini",
        )
        # Should not raise
        config.validate()

    def test_get_rubric_from_content(self):
        """Test getting rubric from content string."""
        rubric_content = "# My Rubric\n## Section 1"
        config = CodeQualityConfig(rubric_content=rubric_content)
        assert config.get_rubric() == rubric_content

    def test_get_rubric_from_path(self, tmp_path):
        """Test getting rubric from file path."""
        rubric_file = tmp_path / "rubric.md"
        rubric_file.write_text("# Test Rubric")

        config = CodeQualityConfig(rubric_path=str(rubric_file))
        assert config.get_rubric() == "# Test Rubric"

    def test_get_default_rubric(self):
        """Test getting default rubric for language."""
        config = CodeQualityConfig(language="cpp")
        rubric = config.get_rubric()
        assert "C++ Code Quality Rubric" in rubric
