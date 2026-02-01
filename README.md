# Code Quality Checker

**AI-assisted code quality assessment for programming education.**

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A library for integrating LLM-based code quality feedback into Gradescope autograders. Provides structured, pedagogically-appropriate feedback on coding style, best practices, and code quality.

## Features

- **Structured Output**: Uses Pydantic models to ensure consistent, parseable AI responses
- **Gradescope Integration**: Native support for Gradescope's JSON result format
- **Multiple AI Providers**: Supports Azure OpenAI and OpenAI
- **Customizable Rubrics**: Built-in rubrics for C++ and Python, with support for custom rubrics
- **Educational Focus**: Feedback designed for learning, not just evaluation

## Installation

```bash
pip install gradescope-ai-grader
```

Or install from source:

```bash
git clone https://github.com/CourseAssist/Code-Quality-Checker.git
cd Code-Quality-Checker
pip install -e .
```

## Quick Start

### Minimal Integration (3 lines of code)

Add code quality checking to your existing autograder with minimal changes:

```python
from gradescope_ai_grader import evaluate_submission

# Read student files
files = {"main.cpp": open("main.cpp").read()}

# Evaluate and get Gradescope-formatted result
quality_test = evaluate_submission(files, max_points=15.0)

# Add to your existing results
results["tests"].append(quality_test)
```

### Full Integration

```python
from gradescope_ai_grader import CodeQualityChecker, CodeQualityConfig

# Configure the checker
config = CodeQualityConfig.from_env(
    max_points=15.0,
    language="cpp",
    assignment_context="Linked list implementation for CS10C",
)

# Create checker instance
checker = CodeQualityChecker(config)

# Evaluate student code
files = {"main.cpp": student_code, "LinkedList.h": header_code}
result = checker.evaluate_safe(files)

# Get Gradescope-formatted output
gradescope_test = checker.to_gradescope_test(result)
print(gradescope_test.to_dict())
```

## Configuration

### Environment Variables

Set these environment variables for the AI provider:

```bash
# Azure OpenAI (default)
GRADESCOPE_AI_PROVIDER=azure
AZURE_AI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_AI_API_KEY=your-api-key
MODEL_NAME=gpt-5

# Or OpenAI
GRADESCOPE_AI_PROVIDER=openai
OPENAI_API_KEY=sk-your-api-key
MODEL_NAME=gpt-5
```

### Programmatic Configuration

```python
from gradescope_ai_grader import CodeQualityConfig

config = CodeQualityConfig(
    provider="azure",
    azure_endpoint="https://your-resource.openai.azure.com/",
    api_key="your-api-key",
    model_name="gpt-5",
    max_points=15.0,
    language="cpp",
    rubric_path="path/to/custom_rubric.md",  # Optional
    assignment_context="Description of the assignment",
)
```

## Rubrics

### Built-in Rubrics

The library includes rubrics for:

- **C++**: Based on Google C++ Style Guide, includes Rule of Three checking
- **Python**: Based on PEP 8, includes Pythonic practices

```python
from gradescope_ai_grader.rubrics import get_rubric, list_available_rubrics

# List available rubrics
print(list_available_rubrics())  # ['cpp', 'python', ...]

# Get a rubric
cpp_rubric = get_rubric("cpp")
```

### Custom Rubrics

Create a markdown file with your rubric:

```markdown
# My Custom Rubric

## Naming Conventions (0 to -2 points)

### DEDUCT points for:
- Non-descriptive variable names (-0.5)
- Inconsistent naming style (-0.5)

## Comments (0 to -2 points)

### DEDUCT points for:
- Missing function documentation (-0.5)
- No comments on complex logic (-0.5)
```

Then use it:

```python
config = CodeQualityConfig.from_env(
    rubric_path="path/to/my_rubric.md"
)
```

## Gradescope Integration

### Directory Structure

```
autograder/
├── source/
│   ├── run_autograder          # Main script
│   ├── setup.sh                # Setup script
│   ├── rubric.md               # Custom rubric (optional)
│   └── gradescope-ai-grader/   # This package (or install via pip)
├── submission/                  # Student files
└── results/
    └── results.json            # Output
```

### setup.sh

```bash
#!/bin/bash
apt-get update && apt-get install -y g++
pip3 install gradescope-ai-grader
```

### run_autograder

```python
#!/usr/bin/env python3
import json
from pathlib import Path
from gradescope_ai_grader import evaluate_submission

# Read submission
files = {f.name: f.read_text() for f in Path("/autograder/submission").glob("*.cpp")}

# Run correctness tests (your existing code)
results = {"tests": run_your_tests()}

# Add code quality check
quality_test = evaluate_submission(
    files=files,
    max_points=15.0,
    assignment_context="Lab 2: Linked Lists",
)
results["tests"].append(quality_test)

# Write results
with open("/autograder/results/results.json", "w") as f:
    json.dump(results, f, indent=2)
```

## Output Format

### CodeQualityResult

```python
{
    "violations": [
        {
            "category": "Naming Conventions",
            "issue": "Variable 'p' is non-descriptive",
            "deduction": -0.5,
            "location": "main.cpp:15",
            "explanation": "Use descriptive names like 'currentNode' or 'nodePtr'"
        }
    ],
    "total_deduction": -0.5,
    "summary": "Good implementation with minor naming issues."
}
```

### Gradescope Test

```python
{
    "name": "Code Quality Assessment",
    "score": 14.5,
    "max_score": 15.0,
    "status": "passed",
    "output": "Code Quality Score: 14.5/15.0\n\nViolations Found (1):...",
    "visibility": "visible"
}
```

## Error Handling

The library provides graceful degradation:

```python
# evaluate_safe() never throws - returns full points if AI unavailable
result = checker.evaluate_safe(files)

# evaluate() may throw - use for debugging
try:
    result = checker.evaluate(files)
except Exception as e:
    print(f"AI evaluation failed: {e}")
```

## API Reference

### CodeQualityChecker

Main class for evaluating code quality.

```python
checker = CodeQualityChecker(config)

# Methods
result = checker.evaluate(files)           # May raise exceptions
result = checker.evaluate_safe(files)      # Never raises, graceful fallback
test = checker.to_gradescope_test(result)  # Convert to Gradescope format
```

### CodeQualityConfig

Configuration dataclass.

```python
config = CodeQualityConfig(
    provider="azure",           # "azure" or "openai"
    model_name="gpt-5",         # Model/deployment name
    max_points=15.0,            # Maximum points
    language="cpp",             # Programming language
    rubric_path=None,           # Path to custom rubric
    rubric_content=None,        # Rubric as string
    assignment_context="",      # Assignment description
    temperature=0.1,            # AI temperature
    timeout=60,                 # Request timeout
)

# Load from environment
config = CodeQualityConfig.from_env(max_points=15.0)
```

### Convenience Function

```python
from gradescope_ai_grader import evaluate_submission

# One-liner for simple cases
test_dict = evaluate_submission(
    files={"main.cpp": code},
    max_points=15.0,
    rubric_path="rubric.md",
    assignment_context="Lab description",
)
```

## Research & Citation

This tool was developed by CourseAssist, Inc. for CS education research. If you use this tool in your research, please cite:

```bibtex
@inproceedings{gradescope-ai-grader,
  title={Beyond Correctness: Teaching Code Quality with AI-Assisted Grading},
  author={Ty Feng},
  year={2026}
}
```

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

MIT License - see [LICENSE](LICENSE) for details.


- CourseAssist, Inc.
