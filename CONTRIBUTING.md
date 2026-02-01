# Contributing to Gradescope AI Grader

Thank you for your interest in contributing to this project! This guide will help you get started.

## Development Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/CourseAssist/Code-Quality-Checker.git
   cd Code-Quality-Checker
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install development dependencies**
   ```bash
   pip install -e ".[dev]"
   ```

4. **Set up environment variables**
   ```bash
   cp examples/.env.example .env
   # Edit .env with your API credentials for testing
   ```

## Code Style

This project uses:
- **Black** for code formatting
- **Ruff** for linting
- **MyPy** for type checking

Before submitting a PR, run:
```bash
black src tests
ruff check src tests
mypy src
```

## Running Tests

```bash
pytest
```

For coverage report:
```bash
pytest --cov=gradescope_ai_grader --cov-report=html
```

## Pull Request Process

1. **Fork** the repository
2. **Create a branch** for your feature: `git checkout -b feature/my-feature`
3. **Make your changes** with clear commit messages
4. **Add tests** for new functionality
5. **Run the test suite** to ensure nothing is broken
6. **Submit a pull request** with a clear description of changes

## Adding New Features

### Adding a New AI Provider

1. Create a new file in `src/gradescope_ai_grader/providers/`
2. Implement the `AIProvider` base class from `providers/base.py`
3. Register the provider in `providers/__init__.py`
4. Add tests in `tests/`

### Adding a New Rubric

1. Create a markdown file in `src/gradescope_ai_grader/rubrics/`
2. Follow the format of existing rubrics (see `cpp_rubric.md`)
3. Register the rubric in `rubrics/__init__.py`

## Reporting Issues

When reporting issues, please include:
- Python version
- Operating system
- Steps to reproduce
- Expected vs actual behavior
- Any error messages

## Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow

## Questions?

Open an issue or contact the maintainers at support@courseassistai.com.
