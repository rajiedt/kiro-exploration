# Python Core Concepts Guide

This guide explains the fundamental Python concepts covered in the practice files. Each section builds upon previous knowledge, progressing from basic to advanced topics.

## 1. Variables and Data Types

Variables in Python are containers that store data values. Python has several built-in data types:

- **String (`str`)**: Text data enclosed in quotes
- **Integer (`int`)**: Whole numbers
- **Float (`float`)**: Decimal numbers
- **Boolean (`bool`)**: True or False values
- **NoneType (`None`)**: Represents absence of value

```python
name = "Alice"      # String
age = 25           # Integer
height = 5.6       # Float
is_student = True  # Boolean
nothing = None     # NoneType
```

Python is dynamically typed, meaning you don't need to declare variable types explicitly.

## 2. Strings

Strings are sequences of characters used to represent text. Python provides many methods for string manipulation:

### Common String Operations
- `upper()` / `lower()`: Change case
- `len()`: Get string length
- `split()`: Split into list
- `replace()`: Replace substrings
- `startswith()` / `endswith()`: Check prefixes/suffixes

### String Formatting
Python offers multiple ways to format strings:
- **f-strings**: `f"Hello {name}"`
- **format()**: `"Hello {}".format(name)`
- **% formatting**: `"Hello %s" % name`

## 3. Lists

Lists are ordered, mutable collections that can store multiple items of different types.

### Key Features
- **Ordered**: Items maintain their position
- **Mutable**: Can be changed after creation
- **Allow duplicates**: Same value can appear multiple times
- **Mixed types**: Can contain different data types

### Common Operations
- `append()`: Add item to end
- `insert()`: Add item at specific position
- `pop()`: Remove and return item
- `remove()`: Remove first occurrence of value

### List Comprehensions
Concise way to create lists:
```python
squares = [x**2 for x in range(5)]  # [0, 1, 4, 9, 16]
evens = [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]
```

## 4. Tuples

Tuples are ordered, immutable collections. Once created, they cannot be changed.

### Characteristics
- **Immutable**: Cannot be modified after creation
- **Ordered**: Items have a defined order
- **Allow duplicates**: Can contain repeated values
- **Indexed**: Access items by position

### Use Cases
- Storing coordinates: `(x, y)`
- Returning multiple values from functions
- Dictionary keys (since they're immutable)

### Tuple Unpacking
```python
coordinates = (10, 20)
x, y = coordinates  # x=10, y=20
```

## 5. Dictionaries

Dictionaries store data as key-value pairs. They are ordered (as of Python 3.7+) and mutable.

### Key Features
- **Key-value pairs**: Each item has a key and associated value
- **Mutable**: Can be modified after creation
- **No duplicates**: Keys must be unique
- **Fast lookups**: Efficient access by key

### Common Operations
- Access: `dict[key]`
- Add/Update: `dict[key] = value`
- Remove: `del dict[key]` or `dict.pop(key)`
- Get all keys: `dict.keys()`
- Get all values: `dict.values()`

### Dictionary Comprehensions
```python
word_lengths = {word: len(word) for word in ["python", "java"]}
```

## 6. Sets

Sets are unordered collections of unique items. They automatically remove duplicates.

### Characteristics
- **Unordered**: No defined order
- **Unique items**: Automatically removes duplicates
- **Mutable**: Can add/remove items
- **Fast membership testing**: Efficient to check if item exists

### Set Operations
- **Union** (`|`): All items from both sets
- **Intersection** (`&`): Items common to both sets
- **Difference** (`-`): Items in first set but not second

## 7. Control Structures - Conditionals

Conditional statements control program flow based on conditions.

### if/elif/else Structure
```python
if condition1:
    # Execute if condition1 is True
elif condition2:
    # Execute if condition2 is True
else:
    # Execute if all conditions are False
```

### Ternary Operator
Shorthand for simple if/else:
```python
result = "Adult" if age >= 18 else "Minor"
```

## 8. Loops

Loops allow repetitive execution of code blocks.

### For Loops
Iterate over sequences (lists, strings, ranges):
```python
for item in sequence:
    # Process each item
```

### While Loops
Continue while condition is True:
```python
while condition:
    # Execute code
    # Update condition to avoid infinite loop
```

### Loop Control
- **break**: Exit loop immediately
- **continue**: Skip to next iteration
- **enumerate()**: Get index and value
- **zip()**: Iterate over multiple sequences

## 9. Functions

Functions are reusable blocks of code that perform specific tasks.

### Function Definition
```python
def function_name(parameters):
    """Optional docstring"""
    # Function body
    return value  # Optional
```

### Function Features
- **Parameters**: Input values
- **Default parameters**: `def func(x, y=10):`
- **Variable arguments**: `*args` for multiple positional arguments
- **Keyword arguments**: `**kwargs` for multiple keyword arguments
- **Return values**: Functions can return data

### Lambda Functions
Anonymous functions for simple operations:
```python
square = lambda x: x**2
```

### Higher-Order Functions
- **map()**: Apply function to all items
- **filter()**: Filter items based on condition
- **reduce()**: Reduce sequence to single value

## 10. Classes and Objects

Object-Oriented Programming (OOP) allows creating custom data types with attributes and methods.

### Class Definition
```python
class ClassName:
    # Class variable (shared by all instances)
    class_var = "shared"
    
    def __init__(self, parameters):
        # Constructor - initializes instance
        self.instance_var = parameters
    
    def method(self):
        # Instance method
        return self.instance_var
```

### Key OOP Concepts
- **Encapsulation**: Bundling data and methods
- **Inheritance**: Creating classes based on existing classes
- **Polymorphism**: Same interface, different implementations
- **Abstraction**: Hiding complex implementation details

### Inheritance
```python
class Child(Parent):
    def __init__(self, parameters):
        super().__init__(parent_parameters)
        # Additional initialization
```

## 11. File Handling

Python provides built-in functions for reading and writing files.

### File Operations
```python
# Writing to file
with open("filename.txt", "w") as file:
    file.write("content")

# Reading from file
with open("filename.txt", "r") as file:
    content = file.read()
```

### File Modes
- **"r"**: Read (default)
- **"w"**: Write (overwrites existing)
- **"a"**: Append
- **"x"**: Create new file
- **"b"**: Binary mode

### Context Managers (`with` statement)
Automatically handles file closing, even if errors occur.

## 12. Exception Handling

Handle errors gracefully to prevent program crashes.

### try/except Structure
```python
try:
    # Code that might raise exception
    risky_operation()
except SpecificError:
    # Handle specific error
    handle_error()
except Exception as e:
    # Handle any other error
    print(f"Error: {e}")
finally:
    # Always executes (cleanup code)
    cleanup()
```

### Common Exception Types
- **ValueError**: Invalid value for operation
- **TypeError**: Wrong data type
- **FileNotFoundError**: File doesn't exist
- **ZeroDivisionError**: Division by zero
- **KeyError**: Dictionary key doesn't exist

### Custom Exceptions
```python
class CustomError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)
```

## 13. Modules and Packages

Modules allow code organization and reuse.

### Importing Modules
```python
import module_name
from module_name import function_name
from module_name import function_name as alias
```

### Built-in Modules
- **math**: Mathematical functions
- **random**: Random number generation
- **datetime**: Date and time handling
- **collections**: Specialized container types
- **re**: Regular expressions
- **os**: Operating system interface

## 14. Comprehensions

Concise syntax for creating collections.

### List Comprehensions
```python
[expression for item in iterable if condition]
```

### Dictionary Comprehensions
```python
{key_expr: value_expr for item in iterable if condition}
```

### Set Comprehensions
```python
{expression for item in iterable if condition}
```

## 15. Generators and Iterators

Memory-efficient ways to handle large datasets.

### Generators
Functions that yield values one at a time:
```python
def generator_function():
    yield value1
    yield value2
```

### Generator Expressions
```python
gen = (x**2 for x in range(10))
```

### Iterator Protocol
Objects that implement `__iter__()` and `__next__()` methods.

## 16. Decorators

Functions that modify or enhance other functions.

### Basic Decorator
```python
def decorator(func):
    def wrapper(*args, **kwargs):
        # Code before function call
        result = func(*args, **kwargs)
        # Code after function call
        return result
    return wrapper

@decorator
def my_function():
    pass
```

### Common Use Cases
- Logging function calls
- Timing execution
- Authentication/authorization
- Caching results

## 17. Context Managers

Objects that define runtime context for code execution.

### Using Context Managers
```python
with context_manager as variable:
    # Code block
    pass
```

### Creating Context Managers
```python
class MyContextManager:
    def __enter__(self):
        # Setup code
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        # Cleanup code
        pass
```

## 18. Regular Expressions

Pattern matching for text processing.

### Common Patterns
- `.`: Any character
- `*`: Zero or more repetitions
- `+`: One or more repetitions
- `?`: Zero or one repetition
- `\d`: Digit
- `\w`: Word character
- `\s`: Whitespace

### re Module Functions
- `re.search()`: Find first match
- `re.findall()`: Find all matches
- `re.sub()`: Replace matches
- `re.match()`: Match at beginning

## 19. Dates and Times

Working with temporal data using the datetime module.

### Key Classes
- **datetime**: Date and time combined
- **date**: Date only
- **time**: Time only
- **timedelta**: Duration between dates/times

### Common Operations
- Current date/time: `datetime.now()`
- Formatting: `strftime()`
- Parsing: `strptime()`
- Arithmetic: Adding/subtracting timedelta

## 20. Advanced Topics

### Multiple Assignment
```python
a, b, c = 1, 2, 3
```

### Unpacking
```python
first, *middle, last = [1, 2, 3, 4, 5]
```

### Built-in Functions
- **enumerate()**: Get index and value
- **zip()**: Combine multiple iterables
- **any()**: True if any element is True
- **all()**: True if all elements are True
- **sorted()**: Return sorted list
- **reversed()**: Return reversed iterator

---

## Learning Path Recommendations

1. **Beginners**: Start with variables, data types, and basic control structures
2. **Intermediate**: Focus on functions, classes, and file handling
3. **Advanced**: Explore decorators, generators, and context managers

## Best Practices

- Use descriptive variable and function names
- Write docstrings for functions and classes
- Handle exceptions appropriately
- Follow PEP 8 style guidelines
- Use list/dict comprehensions for simple transformations
- Prefer `with` statements for file operations
- Use f-strings for string formatting (Python 3.6+)

This guide provides a foundation for understanding Python's core concepts. Practice with the accompanying code files to reinforce these concepts through hands-on experience.