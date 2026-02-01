# C++ Code Quality Rubric

This rubric evaluates C++ code quality based on the Google C++ Style Guide
and general programming best practices, adapted for introductory CS courses.

## Evaluation Categories

### 1. Naming Conventions (0 to -2 points)

#### ACCEPTABLE for introductory courses:
- `using namespace std;` at file scope (with note that this should be avoided in larger projects)
- Simple loop variables like `i`, `j`, `k` in small scopes
- Common abbreviations: `ptr`, `idx`, `num`, `temp` when context is clear

#### DEDUCT points for:
- Non-descriptive names for class members, functions, or important variables (-0.5 each, max -1.5)
- Inconsistent naming style within the same file (-0.5)
- ALL_CAPS for non-constants or non-macros (-0.5)
- Single letter names for non-loop variables with significant scope (-0.5)

#### Style Guide Reference:
- Classes/Structs: `PascalCase` (e.g., `LinkedList`, `TreeNode`)
- Functions/Methods: `PascalCase` or `camelCase` (be consistent)
- Variables: `snake_case` or `camelCase` (be consistent)
- Constants: `kConstantName` or `CONSTANT_NAME`
- Private members: trailing underscore `member_` or prefix `m_member`

---

### 2. Readability (0 to -2 points)

#### ACCEPTABLE:
- Consistent indentation (2 or 4 spaces, or tabs - just be consistent)
- Reasonable line lengths (under 100 characters preferred)
- Logical grouping of related code

#### DEDUCT points for:
- Inconsistent indentation (-0.5)
- Extremely long lines that hurt readability (-0.5)
- No blank lines between logical sections (-0.5)
- Deeply nested code (>3 levels) that could be simplified (-0.5)
- Magic numbers without explanation (-0.5)

---

### 3. Comments and Documentation (0 to -2 points)

#### ACCEPTABLE:
- Brief function comments explaining purpose
- Comments for non-obvious logic
- No comments for self-explanatory code

#### DEDUCT points for:
- No comments on complex algorithms or non-obvious logic (-0.5 to -1)
- Missing function/method documentation for public interfaces (-0.5)
- Outdated comments that don't match code (-0.5)
- Commented-out code left in submission (-0.5)
- Over-commenting obvious code (minor, -0.25)

---

### 4. Input Validation and Error Handling (0 to -2 points)

#### DEDUCT points for:
- Not checking file operations (open, read, write) (-0.5 to -1)
- Not validating user input (-0.5)
- Ignoring return values of functions that can fail (-0.5)
- No bounds checking on array/vector access where appropriate (-0.5)

---

### 5. Efficiency and Best Practices (0 to -2 points)

#### DEDUCT points for:
- Passing large objects by value instead of const reference (-0.5)
  - e.g., `void func(string s)` should be `void func(const string& s)`
- Unnecessary copies in loops (-0.5)
- Using `new`/`delete` when smart pointers or containers would be better (-0.5)
- Inefficient algorithms when better options are obvious (-0.5 to -1)

#### ACCEPTABLE:
- Using raw pointers for learning data structures (this is educational)
- Simple implementations over optimized ones (clarity over performance for learning)

---

### 6. C++ Specific: Rule of Three/Five (0 to -3 points)

**If a class manages dynamic memory (uses `new`), check for:**

#### DEDUCT points for:
- Missing destructor when class uses `new` (-1)
- Missing copy constructor when class has pointer members (-1)
- Missing copy assignment operator when class has pointer members (-1)

#### Note:
For introductory courses, if the assignment doesn't require copy semantics,
a note explaining this is acceptable. However, memory leaks from missing
destructors should always be flagged.

---

### 7. General Problems (0 to -2 points)

#### DEDUCT points for:
- Memory leaks (missing delete for new) (-1)
- Potential null pointer dereferences (-0.5)
- Uninitialized variables (-0.5)
- Resource leaks (files not closed, etc.) (-0.5)

---

## Scoring Summary

| Category | Max Deduction |
|----------|---------------|
| Naming Conventions | -2 |
| Readability | -2 |
| Comments/Documentation | -2 |
| Input Validation | -2 |
| Efficiency/Best Practices | -2 |
| Rule of Three | -3 |
| General Problems | -2 |
| **Total Possible Deduction** | **-15** |

## Important Notes for Evaluators

1. **Be Educational**: Explain why each issue matters for professional development
2. **Be Proportional**: Minor issues get minor deductions
3. **Consider Context**: What's acceptable depends on course level and assignment goals
4. **Be Consistent**: Apply the same standards to all submissions
5. **Encourage Growth**: Phrase feedback constructively
