"""
Default rubric templates for different programming languages.
"""

from pathlib import Path

RUBRICS_DIR = Path(__file__).parent

AVAILABLE_RUBRICS = {
    "cpp": RUBRICS_DIR / "cpp_rubric.md",
    "c++": RUBRICS_DIR / "cpp_rubric.md",
    "python": RUBRICS_DIR / "python_rubric.md",
    "py": RUBRICS_DIR / "python_rubric.md",
}


def get_rubric(language: str) -> str:
    """Get the default rubric for a language.

    Args:
        language: Programming language (e.g., "cpp", "python")

    Returns:
        Rubric content as string

    Raises:
        ValueError: If language is not supported
    """
    language = language.lower()
    if language not in AVAILABLE_RUBRICS:
        available = list(set(AVAILABLE_RUBRICS.keys()))
        raise ValueError(
            f"No default rubric for '{language}'. "
            f"Available: {available}"
        )

    rubric_path = AVAILABLE_RUBRICS[language]
    return rubric_path.read_text()


def list_available_rubrics() -> list:
    """List all available default rubrics."""
    return list(set(AVAILABLE_RUBRICS.keys()))
