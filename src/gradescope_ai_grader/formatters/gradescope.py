"""
Gradescope output formatter.
"""

import json
from typing import List, Dict, Any, Optional
from pathlib import Path

from ..models import CodeQualityResult, GradescopeTest


class GradescopeFormatter:
    """Formatter for Gradescope autograder output.

    Gradescope expects a specific JSON format in /autograder/results/results.json
    This formatter helps create properly formatted output.
    """

    def __init__(self, output_path: str = "/autograder/results/results.json"):
        """Initialize the formatter.

        Args:
            output_path: Path to write results JSON
        """
        self.output_path = Path(output_path)

    def format_test(
        self,
        result: CodeQualityResult,
        max_points: float,
        test_name: str = "Code Quality Assessment",
        visibility: str = "visible",
    ) -> Dict[str, Any]:
        """Format a code quality result as a Gradescope test.

        Args:
            result: CodeQualityResult from evaluation
            max_points: Maximum points for the test
            test_name: Display name for the test
            visibility: When to show results to students

        Returns:
            Dictionary in Gradescope test format
        """
        score = result.get_score(max_points)

        return {
            "name": test_name,
            "score": score,
            "max_score": max_points,
            "status": "passed" if score > 0 else "failed",
            "output": result.format_feedback(max_points),
            "visibility": visibility,
        }

    def create_results(
        self,
        tests: List[Dict[str, Any]],
        score: Optional[float] = None,
        execution_time: Optional[float] = None,
        output: Optional[str] = None,
        visibility: str = "visible",
        stdout_visibility: str = "visible",
    ) -> Dict[str, Any]:
        """Create a complete Gradescope results object.

        Args:
            tests: List of test result dictionaries
            score: Override total score (calculated from tests if None)
            execution_time: Total execution time in seconds
            output: Top-level output message
            visibility: Default visibility for tests
            stdout_visibility: Visibility for stdout

        Returns:
            Complete results dictionary for Gradescope
        """
        results = {
            "tests": tests,
            "visibility": visibility,
            "stdout_visibility": stdout_visibility,
        }

        if score is not None:
            results["score"] = score

        if execution_time is not None:
            results["execution_time"] = execution_time

        if output:
            results["output"] = output

        return results

    def write_results(self, results: Dict[str, Any]) -> None:
        """Write results to the Gradescope output file.

        Args:
            results: Complete results dictionary
        """
        self.output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.output_path, "w") as f:
            json.dump(results, f, indent=2)

    def add_code_quality_test(
        self,
        existing_results: Dict[str, Any],
        quality_result: CodeQualityResult,
        max_points: float,
        test_name: str = "Code Quality Assessment",
    ) -> Dict[str, Any]:
        """Add a code quality test to existing Gradescope results.

        This is useful when integrating with an existing autograder
        that already has correctness tests.

        Args:
            existing_results: Existing Gradescope results dictionary
            quality_result: CodeQualityResult from evaluation
            max_points: Maximum points for code quality
            test_name: Display name for the test

        Returns:
            Updated results dictionary with code quality test added
        """
        quality_test = self.format_test(
            quality_result,
            max_points,
            test_name,
        )

        if "tests" not in existing_results:
            existing_results["tests"] = []

        existing_results["tests"].append(quality_test)

        return existing_results
