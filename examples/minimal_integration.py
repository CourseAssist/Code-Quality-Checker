#!/usr/bin/env python3
"""
Minimal integration example.

This shows the simplest way to add code quality checking to an existing
Gradescope autograder. Just add these few lines to your run_autograder script.
"""

import json
from pathlib import Path
from gradescope_ai_grader import evaluate_submission

# Assuming you already have a results dictionary with correctness tests
existing_results = {
    "tests": [
        {"name": "Test 1", "score": 20, "max_score": 20, "status": "passed", "output": "OK"},
        {"name": "Test 2", "score": 15, "max_score": 20, "status": "failed", "output": "Wrong output"},
        # ... more tests
    ]
}

# Read student code
submission_dir = Path("/autograder/submission")
files = {f.name: f.read_text() for f in submission_dir.glob("*.cpp")}

# Add code quality check with ONE function call
quality_test = evaluate_submission(
    files=files,
    max_points=15.0,
    assignment_context="Linked list implementation",
)

# Add to your results
existing_results["tests"].append(quality_test)

# Write results
with open("/autograder/results/results.json", "w") as f:
    json.dump(existing_results, f, indent=2)
