# Project Structure

## Root Directory Layout
```
/
├── .kiro/                          # Kiro configuration and steering
│   └── steering/                   # AI assistant guidance files
├── python_concepts_practice.py     # Comprehensive Python concepts tutorial
└── python_exercises.py             # Hands-on practice exercises
```

## File Organization

### `python_concepts_practice.py`
- **Purpose**: Complete reference covering 20 fundamental Python concepts
- **Structure**: Numbered sections (1-20) with clear separators
- **Content**: Each section includes theory, examples, and practical demonstrations
- **Concepts covered**: Variables, data types, control structures, OOP, file handling, advanced topics

### `python_exercises.py` 
- **Purpose**: Interactive exercises to practice Python skills
- **Structure**: 6 practical exercises with TODO sections for learners
- **Content**: Real-world problems like calculators, games, file management
- **Exercises**: Calculator, word counter, guessing game, grade manager, file organizer, password generator

## Code Organization Patterns

### Section Structure
```python
# ============================================================================
# N. SECTION TITLE
# ============================================================================

print("\n" + "=" * 50)
print("N. SECTION TITLE")
print("=" * 50)

# Implementation code here
```

### Function/Class Patterns
- Clear docstrings explaining purpose
- Example usage provided after definitions
- Error handling where appropriate
- Demonstration of both basic and advanced usage

## File Naming Conventions
- Use descriptive, lowercase names with underscores
- Python files use `.py` extension
- Generated files (like `sample.txt`) are temporary and can be ignored
- No external configuration files required

## Development Guidelines
- Each file should be self-contained and runnable
- Code should progress from simple to complex concepts
- Include both educational comments and practical examples
- Maintain consistent formatting and style throughout