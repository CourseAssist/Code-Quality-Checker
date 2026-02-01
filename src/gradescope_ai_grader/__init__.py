"""
Gradescope AI Grader - AI-powered code quality assessment for programming education.

A library for integrating LLM-based code quality feedback into Gradescope autograders.
"""

__version__ = "0.1.0"

from .models import RubricViolation, CodeQualityResult, GradescopeTest
from .checker import CodeQualityChecker
from .config import CodeQualityConfig

__all__ = [
    "CodeQualityChecker",
    "CodeQualityConfig",
    "RubricViolation",
    "CodeQualityResult",
    "GradescopeTest",
]
