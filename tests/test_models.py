"""Tests for Pydantic models."""

import pytest
from gradescope_ai_grader.models import RubricViolation, CodeQualityResult, GradescopeTest


class TestRubricViolation:
    """Tests for RubricViolation model."""

    def test_create_violation(self):
        """Test creating a basic violation."""
        violation = RubricViolation(
            category="Naming",
            issue="Non-descriptive variable name",
            deduction=-0.5,
            location="main.cpp:10",
            explanation="Use descriptive names",
        )
        assert violation.category == "Naming"
        assert violation.deduction == -0.5
        assert violation.location == "main.cpp:10"

    def test_violation_without_location(self):
        """Test violation with optional location omitted."""
        violation = RubricViolation(
            category="Comments",
            issue="Missing documentation",
            deduction=-1.0,
            explanation="Add function documentation",
        )
        assert violation.location is None

    def test_format_feedback(self):
        """Test formatting violation as feedback."""
        violation = RubricViolation(
            category="Naming",
            issue="Variable 'x' is non-descriptive",
            deduction=-0.5,
            location="main.cpp:10",
            explanation="Use meaningful names like 'count' or 'index'",
        )
        feedback = violation.format_feedback()
        assert "[Naming]" in feedback
        assert "(main.cpp:10)" in feedback
        assert "-0.5" in feedback


class TestCodeQualityResult:
    """Tests for CodeQualityResult model."""

    def test_empty_result(self):
        """Test result with no violations."""
        result = CodeQualityResult(
            violations=[],
            total_deduction=0.0,
            summary="Great code!",
        )
        assert result.get_score(15.0) == 15.0

    def test_result_with_violations(self):
        """Test result with violations."""
        violations = [
            RubricViolation(
                category="Naming",
                issue="Bad name",
                deduction=-0.5,
                explanation="Fix it",
            ),
            RubricViolation(
                category="Comments",
                issue="Missing docs",
                deduction=-1.0,
                explanation="Add docs",
            ),
        ]
        result = CodeQualityResult(
            violations=violations,
            total_deduction=-1.5,
            summary="Minor issues",
        )
        assert result.get_score(15.0) == 13.5

    def test_score_clamping(self):
        """Test that score is clamped between 0 and max."""
        result = CodeQualityResult(
            violations=[],
            total_deduction=-20.0,  # More than max points
            summary="Many issues",
        )
        assert result.get_score(15.0) == 0.0

    def test_format_feedback_with_violations(self):
        """Test formatting full feedback."""
        violations = [
            RubricViolation(
                category="Naming",
                issue="Bad name",
                deduction=-0.5,
                explanation="Fix it",
            ),
        ]
        result = CodeQualityResult(
            violations=violations,
            total_deduction=-0.5,
            summary="Minor issues",
        )
        feedback = result.format_feedback(15.0)
        assert "14.5/15.0" in feedback
        assert "Violations Found (1)" in feedback


class TestGradescopeTest:
    """Tests for GradescopeTest model."""

    def test_create_test(self):
        """Test creating a Gradescope test."""
        test = GradescopeTest(
            name="Code Quality",
            score=14.5,
            max_score=15.0,
            status="passed",
            output="Good job!",
        )
        assert test.name == "Code Quality"
        assert test.status == "passed"

    def test_to_dict(self):
        """Test converting to dictionary."""
        test = GradescopeTest(
            name="Code Quality",
            score=14.5,
            max_score=15.0,
            status="passed",
            output="Good job!",
            visibility="visible",
        )
        d = test.to_dict()
        assert d["name"] == "Code Quality"
        assert d["score"] == 14.5
        assert d["visibility"] == "visible"
