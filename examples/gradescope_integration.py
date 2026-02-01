#!/usr/bin/env python3
"""
Full Gradescope autograder integration example.

This example shows how to integrate the code quality checker into
an existing Gradescope autograder with correctness tests.

Directory structure expected by Gradescope:
/autograder/
    source/             # Your autograder files
        run_autograder  # Main script (this file)
        setup.sh        # Setup script
        config.json     # Configuration
        rubric.md       # Custom rubric (optional)
    submission/         # Student submission
        main.cpp
        ...
    results/
        results.json    # Output file
"""

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Any

# Add the package to path if not installed
# sys.path.insert(0, '/autograder/source')

from gradescope_ai_grader import CodeQualityChecker, CodeQualityConfig
from gradescope_ai_grader.formatters import GradescopeFormatter


# Paths
SUBMISSION_DIR = Path("/autograder/submission")
SOURCE_DIR = Path("/autograder/source")
RESULTS_FILE = Path("/autograder/results/results.json")


def read_submission_files(extensions: List[str] = None) -> Dict[str, str]:
    """Read all submission files with given extensions.

    Args:
        extensions: List of file extensions to include (e.g., [".cpp", ".h"])
                   If None, reads all files.

    Returns:
        Dictionary mapping filename to content
    """
    if extensions is None:
        extensions = [".cpp", ".h", ".hpp", ".c"]

    files = {}
    for ext in extensions:
        for filepath in SUBMISSION_DIR.glob(f"*{ext}"):
            try:
                files[filepath.name] = filepath.read_text()
            except Exception as e:
                print(f"Warning: Could not read {filepath}: {e}")

    return files


def run_correctness_tests() -> List[Dict[str, Any]]:
    """Run your existing correctness tests.

    This is a placeholder - replace with your actual test runner.

    Returns:
        List of Gradescope test result dictionaries
    """
    tests = []

    # Example: Run compilation test
    compile_result = subprocess.run(
        ["g++", "-std=c++17", "-o", "program"] + list(SUBMISSION_DIR.glob("*.cpp")),
        capture_output=True,
        text=True,
        cwd=SUBMISSION_DIR,
    )

    tests.append({
        "name": "Compilation",
        "score": 10 if compile_result.returncode == 0 else 0,
        "max_score": 10,
        "status": "passed" if compile_result.returncode == 0 else "failed",
        "output": compile_result.stderr if compile_result.returncode != 0 else "Compiled successfully",
    })

    # Add more correctness tests here...
    # Example: unit tests, output comparison, etc.

    return tests


def run_code_quality_check(files: Dict[str, str]) -> Dict[str, Any]:
    """Run the AI-powered code quality check.

    Args:
        files: Dictionary of filename -> content

    Returns:
        Gradescope test result dictionary
    """
    # Load configuration
    config = CodeQualityConfig.from_env(
        max_points=15.0,
        language="cpp",
        assignment_context="Linked list implementation for CS10C Data Structures course.",
    )

    # Check for custom rubric
    custom_rubric = SOURCE_DIR / "rubric.md"
    if custom_rubric.exists():
        config.rubric_path = str(custom_rubric)

    # Create checker and evaluate
    try:
        checker = CodeQualityChecker(config)
        result = checker.evaluate_safe(files)
        gradescope_test = checker.to_gradescope_test(result)
        return gradescope_test.to_dict()
    except Exception as e:
        # Graceful fallback if AI is unavailable
        return {
            "name": "Code Quality Assessment",
            "score": 15,  # Give full points if check unavailable
            "max_score": 15,
            "status": "passed",
            "output": f"Code quality check unavailable ({str(e)}). Full points awarded.",
        }


def main():
    """Main autograder entry point."""
    print("Starting autograder...")

    # Initialize results
    results = {
        "tests": [],
        "visibility": "visible",
        "stdout_visibility": "visible",
    }

    # Read submission files
    files = read_submission_files()
    if not files:
        results["output"] = "No source files found in submission."
        results["tests"].append({
            "name": "File Check",
            "score": 0,
            "max_score": 100,
            "status": "failed",
            "output": "No .cpp or .h files found in submission.",
        })
    else:
        print(f"Found {len(files)} source files: {list(files.keys())}")

        # Run correctness tests (85 points)
        print("Running correctness tests...")
        correctness_tests = run_correctness_tests()
        results["tests"].extend(correctness_tests)

        # Run code quality check (15 points)
        print("Running code quality check...")
        quality_test = run_code_quality_check(files)
        results["tests"].append(quality_test)

    # Write results
    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(RESULTS_FILE, "w") as f:
        json.dump(results, f, indent=2)

    print(f"Results written to {RESULTS_FILE}")
    print("Autograder complete.")


if __name__ == "__main__":
    main()
