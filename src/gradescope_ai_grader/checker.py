"""
Main CodeQualityChecker class for evaluating student code.
"""

import textwrap
from typing import Dict, Optional, List
from pathlib import Path

from .models import CodeQualityResult, GradescopeTest, RubricViolation
from .config import CodeQualityConfig
from .providers import get_provider, AIProvider


class CodeQualityChecker:
    """AI-powered code quality checker for educational autograding.

    This class provides the main interface for evaluating student code
    submissions against a rubric using large language models.

    Example:
        >>> from gradescope_ai_grader import CodeQualityChecker, CodeQualityConfig
        >>> config = CodeQualityConfig.from_env(max_points=15.0)
        >>> checker = CodeQualityChecker(config)
        >>> result = checker.evaluate({"main.cpp": code_content})
        >>> gradescope_test = checker.to_gradescope_test(result)
    """

    def __init__(
        self,
        config: Optional[CodeQualityConfig] = None,
        provider: Optional[AIProvider] = None,
    ):
        """Initialize the code quality checker.

        Args:
            config: Configuration object. If None, loads from environment.
            provider: Custom AI provider. If None, creates from config.
        """
        self.config = config or CodeQualityConfig.from_env()
        self.config.validate()

        if provider:
            self.provider = provider
        else:
            self.provider = self._create_provider()

        self.rubric = self.config.get_rubric()

    def _create_provider(self) -> AIProvider:
        """Create the AI provider based on configuration."""
        if self.config.provider == "azure":
            return get_provider(
                "azure",
                endpoint=self.config.azure_endpoint,
                api_key=self.config.api_key,
                model_name=self.config.model_name,
                api_version=self.config.azure_api_version,
                temperature=self.config.temperature,
                max_tokens=self.config.max_tokens,
                timeout=self.config.timeout,
            )
        elif self.config.provider == "openai":
            return get_provider(
                "openai",
                api_key=self.config.openai_api_key,
                model_name=self.config.model_name,
                temperature=self.config.temperature,
                max_tokens=self.config.max_tokens,
                timeout=self.config.timeout,
            )
        else:
            raise ValueError(f"Unknown provider: {self.config.provider}")

    def evaluate(
        self,
        files: Dict[str, str],
        assignment_context: Optional[str] = None,
        static_analysis_output: Optional[str] = None,
    ) -> CodeQualityResult:
        """Evaluate code quality of submitted files.

        Args:
            files: Dictionary mapping filename to file content
            assignment_context: Additional context about the assignment
            static_analysis_output: Output from static analysis tools (optional)

        Returns:
            CodeQualityResult with violations and feedback
        """
        # Build the prompts
        system_prompt = self._build_system_prompt()
        user_prompt = self._build_user_prompt(
            files,
            assignment_context or self.config.assignment_context,
            static_analysis_output,
        )

        # Call the AI provider
        result = self.provider.evaluate(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            response_model=CodeQualityResult,
        )

        # Ensure deductions don't exceed max points
        result = self._clamp_deductions(result)

        return result

    def evaluate_safe(
        self,
        files: Dict[str, str],
        assignment_context: Optional[str] = None,
        static_analysis_output: Optional[str] = None,
    ) -> CodeQualityResult:
        """Evaluate code quality with graceful error handling.

        If the AI evaluation fails, returns a result with no deductions
        and a message indicating the check was unavailable.

        Args:
            files: Dictionary mapping filename to file content
            assignment_context: Additional context about the assignment
            static_analysis_output: Output from static analysis tools (optional)

        Returns:
            CodeQualityResult (may indicate unavailability on error)
        """
        try:
            return self.evaluate(files, assignment_context, static_analysis_output)
        except Exception as e:
            return CodeQualityResult(
                violations=[],
                total_deduction=0.0,
                summary=f"Code quality check unavailable: {str(e)}. "
                        "No deductions applied. Manual review may be required.",
            )

    def to_gradescope_test(
        self,
        result: CodeQualityResult,
        test_name: str = "Code Quality Assessment",
        visibility: str = "visible",
    ) -> GradescopeTest:
        """Convert evaluation result to Gradescope test format.

        Args:
            result: CodeQualityResult from evaluate()
            test_name: Name for the Gradescope test
            visibility: Gradescope visibility setting

        Returns:
            GradescopeTest ready for JSON serialization
        """
        score = result.get_score(self.config.max_points)
        status = "passed" if score > 0 else "failed"

        return GradescopeTest(
            name=test_name,
            score=score,
            max_score=self.config.max_points,
            status=status,
            output=result.format_feedback(self.config.max_points),
            visibility=visibility,
        )

    def _build_system_prompt(self) -> str:
        """Build the system prompt for the AI."""
        return textwrap.dedent(f"""
            You are a code quality evaluator for a programming course.
            Your role is to provide constructive, educational feedback on student code.

            IMPORTANT GUIDELINES:
            1. Be constructive and educational, not harsh or discouraging
            2. Focus on helping students learn professional coding practices
            3. Use the provided rubric EXACTLY for determining deductions
            4. Reference specific line numbers when possible
            5. Explain WHY each issue matters, not just what's wrong
            6. Consider the student's level - this is an educational context

            RUBRIC:
            {self.rubric}

            OUTPUT REQUIREMENTS:
            - Return violations as a structured list
            - Each violation must have: category, issue, deduction (negative), location (if applicable), explanation
            - total_deduction should be the sum of all violation deductions
            - Provide a constructive summary with specific suggestions for improvement
        """).strip()

    def _build_user_prompt(
        self,
        files: Dict[str, str],
        assignment_context: str,
        static_analysis_output: Optional[str],
    ) -> str:
        """Build the user prompt with code and context."""
        parts = []

        if assignment_context:
            parts.append(f"ASSIGNMENT CONTEXT:\n{assignment_context}\n")

        if static_analysis_output:
            parts.append(f"STATIC ANALYSIS OUTPUT:\n{static_analysis_output}\n")

        parts.append("CODE TO EVALUATE:\n")
        for filename, content in files.items():
            parts.append(f"--- {filename} ---")
            # Add line numbers for easier reference
            numbered_lines = []
            for i, line in enumerate(content.split("\n"), 1):
                numbered_lines.append(f"{i:4d} | {line}")
            parts.append("\n".join(numbered_lines))
            parts.append("")

        parts.append(
            "Please evaluate this code according to the rubric and provide "
            "structured feedback with specific violations and educational explanations."
        )

        return "\n".join(parts)

    def _clamp_deductions(self, result: CodeQualityResult) -> CodeQualityResult:
        """Ensure total deductions don't exceed max points."""
        max_deduction = -self.config.max_points

        if result.total_deduction < max_deduction:
            # Recalculate to cap at max
            result.total_deduction = max_deduction

        return result


def evaluate_submission(
    files: Dict[str, str],
    max_points: float = 15.0,
    rubric_path: Optional[str] = None,
    assignment_context: str = "",
) -> Dict:
    """Convenience function for quick evaluation.

    This function creates a checker, evaluates the files, and returns
    a Gradescope-compatible dictionary.

    Args:
        files: Dictionary mapping filename to file content
        max_points: Maximum points for code quality
        rubric_path: Path to custom rubric file (optional)
        assignment_context: Context about the assignment

    Returns:
        Dictionary in Gradescope test format
    """
    config = CodeQualityConfig.from_env(
        max_points=max_points,
        rubric_path=rubric_path,
        assignment_context=assignment_context,
    )

    checker = CodeQualityChecker(config)
    result = checker.evaluate_safe(files)
    gradescope_test = checker.to_gradescope_test(result)

    return gradescope_test.to_dict()
