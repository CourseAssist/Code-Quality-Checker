# Python Code Quality Rubric

This rubric evaluates Python code quality based on PEP 8 style guidelines
and general programming best practices, adapted for introductory CS courses.

## Evaluation Categories

### 1. Naming Conventions (0 to -2 points)

#### ACCEPTABLE for introductory courses:
- Simple loop variables like `i`, `j`, `k` in small scopes
- Common abbreviations when context is clear

#### DEDUCT points for:
- Non-descriptive names for functions or important variables (-0.5 each, max -1.5)
- Using `camelCase` instead of `snake_case` for functions/variables (-0.5)
- Single letter names for non-loop variables with significant scope (-0.5)
- Class names not in `PascalCase` (-0.5)

#### PEP 8 Reference:
- Functions/Variables: `snake_case` (e.g., `calculate_total`, `user_name`)
- Classes: `PascalCase` (e.g., `LinkedList`, `StudentRecord`)
- Constants: `UPPER_SNAKE_CASE` (e.g., `MAX_SIZE`, `DEFAULT_VALUE`)
- Private members: leading underscore `_private_var`

---

### 2. Readability (0 to -2 points)

#### ACCEPTABLE:
- 4-space indentation (PEP 8 standard)
- Lines under 79-100 characters
- Logical grouping of related code

#### DEDUCT points for:
- Inconsistent indentation (-0.5)
- Extremely long lines that hurt readability (-0.5)
- No blank lines between functions or logical sections (-0.5)
- Deeply nested code (>3 levels) that could be simplified (-0.5)
- Magic numbers without explanation (-0.5)

---

### 3. Comments and Documentation (0 to -2 points)

#### ACCEPTABLE:
- Docstrings for functions explaining purpose, parameters, and returns
- Comments for non-obvious logic
- No comments for self-explanatory code

#### DEDUCT points for:
- Missing docstrings for public functions (-0.5 each, max -1)
- No comments on complex algorithms (-0.5)
- Outdated comments that don't match code (-0.5)
- Commented-out code left in submission (-0.5)

---

### 4. Input Validation and Error Handling (0 to -2 points)

#### DEDUCT points for:
- Not checking file operations with try/except (-0.5 to -1)
- Not validating user input or function parameters (-0.5)
- Bare `except:` clauses that catch everything (-0.5)
- Ignoring exceptions silently (`except: pass`) (-0.5)

---

### 5. Pythonic Practices (0 to -2 points)

#### DEDUCT points for:
- Using `range(len(list))` instead of direct iteration (-0.5)
- Not using list comprehensions where appropriate (-0.5)
- Using `== True` or `== False` instead of truthiness (-0.25)
- Not using `with` statement for file handling (-0.5)
- Mutable default arguments in functions (-0.5)

#### ACCEPTABLE for introductory courses:
- Simple for loops instead of comprehensions (clarity over brevity)
- Explicit comparisons when learning conditionals

---

### 6. Code Organization (0 to -2 points)

#### DEDUCT points for:
- All code at module level (no functions or classes) (-1)
- No `if __name__ == "__main__":` guard for runnable scripts (-0.5)
- Import statements not at top of file (-0.5)
- Wildcard imports `from module import *` (-0.5)

---

### 7. General Problems (0 to -2 points)

#### DEDUCT points for:
- Unused variables or imports (-0.5)
- Potential runtime errors (index out of bounds, etc.) (-0.5)
- Shadowing built-in names (`list`, `str`, `id`, etc.) (-0.5)
- Global variable usage where parameters would be better (-0.5)

---

## Scoring Summary

| Category | Max Deduction |
|----------|---------------|
| Naming Conventions | -2 |
| Readability | -2 |
| Comments/Documentation | -2 |
| Input Validation | -2 |
| Pythonic Practices | -2 |
| Code Organization | -2 |
| General Problems | -2 |
| **Total Possible Deduction** | **-14** |

## Important Notes for Evaluators

1. **Be Educational**: Explain why each issue matters and how to fix it
2. **Be Proportional**: Minor style issues get minor deductions
3. **Consider Context**: Introductory students are still learning
4. **Encourage Pythonic Code**: But don't penalize clear, working code heavily
5. **Focus on Learning**: The goal is improvement, not perfection
