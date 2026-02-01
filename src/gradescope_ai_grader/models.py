"""
Pydantic models for structured AI output and Gradescope integration.
"""

from typing import List, Optional, Literal
from pydantic import BaseModel, Field


class RubricViolation(BaseModel):
    """Represents a single rubric violation found in student code."""

    category: str = Field(
        description="Category from rubric (e.g., 'Naming Conventions', 'Comments', 'Efficiency')"
    )
    issue: str = Field(
        description="Specific issue found in the code"
    )
    deduction: float = Field(
        description="Points to deduct (should be negative or zero)"
    )
    location: Optional[str] = Field(
        default=None,
        description="File and line number if applicable (e.g., 'main.cpp:42')"
    )
    explanation: str = Field(
        description="Educational explanation for the student about why this matters"
    )

    def format_feedback(self) -> str:
        """Format this violation as human-readable feedback."""
        location_str = f" ({self.location})" if self.location else ""
        return (
            f"[{self.category}]{location_str}: {self.issue}\n"
            f"  Deduction: {self.deduction} points\n"
            f"  {self.explanation}"
        )


class CodeQualityResult(BaseModel):
    """Structured result of code quality evaluation."""

    violations: List[RubricViolation] = Field(
        default_factory=list,
        description="List of rubric violations found in the code"
    )
    total_deduction: float = Field(
        description="Total points to deduct (sum of all violation deductions)"
    )
    summary: str = Field(
        description="Overall summary of code quality with constructive feedback"
    )

    def get_score(self, max_points: float) -> float:
        """Calculate the final score given maximum points."""
        score = max_points + self.total_deduction  # deduction is negative
        return max(0.0, min(max_points, score))  # Clamp between 0 and max

    def format_feedback(self, max_points: float) -> str:
        """Format the complete result as human-readable feedback."""
        score = self.get_score(max_points)

        lines = [
            f"Code Quality Score: {score:.1f}/{max_points:.1f}",
            "",
            "=" * 50,
        ]

        if self.violations:
            lines.append(f"Violations Found ({len(self.violations)}):")
            lines.append("")
            for i, violation in enumerate(self.violations, 1):
                lines.append(f"{i}. {violation.format_feedback()}")
                lines.append("")
        else:
            lines.append("No violations found. Great job!")
            lines.append("")

        lines.extend([
            "=" * 50,
            "Summary:",
            self.summary,
        ])

        return "\n".join(lines)


class GradescopeTest(BaseModel):
    """Gradescope-compatible test result format."""

    name: str = Field(
        default="Code Quality Assessment",
        description="Name of the test"
    )
    score: float = Field(
        description="Points earned"
    )
    max_score: float = Field(
        description="Maximum possible points"
    )
    status: Literal["passed", "failed"] = Field(
        description="Test status"
    )
    output: str = Field(
        description="Detailed feedback output"
    )
    visibility: Literal["visible", "hidden", "after_due_date", "after_published"] = Field(
        default="visible",
        description="When the test result is visible to students"
    )

    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization."""
        return {
            "name": self.name,
            "score": self.score,
            "max_score": self.max_score,
            "status": self.status,
            "output": self.output,
            "visibility": self.visibility,
        }
