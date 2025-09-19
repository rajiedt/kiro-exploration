#!/usr/bin/env python3
"""
Python Concepts Practice - A comprehensive guide covering all fundamental Python concepts
Author: Practice Session
Date: 2025-09-19
"""

# ============================================================================
# 1. VARIABLES AND DATA TYPES
# ============================================================================

print("=" * 50)
print("1. VARIABLES AND DATA TYPES")
print("=" * 50)

# Basic data types
name = "Alice"  # String
age = 25  # Integer
height = 5.6  # Float
is_student = True  # Boolean
nothing = None  # NoneType

print(f"Name: {name} (type: {type(name).__name__})")
print(f"Age: {age} (type: {type(age).__name__})")
print(f"Height: {height} (type: {type(height).__name__})")
print(f"Is Student: {is_student} (type: {type(is_student).__name__})")
print(f"Nothing: {nothing} (type: {type(nothing).__name__})")

# ============================================================================
# 2. STRINGS
# ============================================================================

print("\n" + "=" * 50)
print("2. STRING OPERATIONS")
print("=" * 50)

text = "Python Programming"
print(f"Original: {text}")
print(f"Uppercase: {text.upper()}")
print(f"Lowercase: {text.lower()}")
print(f"Length: {len(text)}")
print(f"Split: {text.split()}")
print(f"Replace: {text.replace('Python', 'Java')}")
print(f"Starts with 'Python': {text.startswith('Python')}")

# String formatting
name = "Bob"
score = 95.5
print(f"f-string: {name} scored {score:.1f}%")
print("format(): {} scored {:.1f}%".format(name, score))
print("% formatting: %s scored %.1f%%" % (name, score))

# ============================================================================
# 3. LISTS
# ============================================================================

print("\n" + "=" * 50)
print("3. LISTS")
print("=" * 50)

# Creating and manipulating lists
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]

print(f"Fruits: {fruits}")
print(f"Numbers: {numbers}")

# List operations
fruits.append("grape")
fruits.insert(1, "mango")
print(f"After adding: {fruits}")

removed = fruits.pop()
print(f"Removed: {removed}, Remaining: {fruits}")

# List comprehension
squares = [x**2 for x in range(1, 6)]
even_numbers = [x for x in range(1, 11) if x % 2 == 0]
print(f"Squares: {squares}")
print(f"Even numbers: {even_numbers}")

# ============================================================================
# 4. TUPLES
# ============================================================================

print("\n" + "=" * 50)
print("4. TUPLES")
print("=" * 50)

coordinates = (10, 20)
person = ("John", 30, "Engineer")

print(f"Coordinates: {coordinates}")
print(f"Person: {person}")
print(f"X coordinate: {coordinates[0]}")
print(f"Name: {person[0]}, Age: {person[1]}, Job: {person[2]}")

# Tuple unpacking
x, y = coordinates
name, age, job = person
print(f"Unpacked coordinates: x={x}, y={y}")
print(f"Unpacked person: {name}, {age}, {job}")

# ============================================================================
# 5. DICTIONARIES
# ============================================================================

print("\n" + "=" * 50)
print("5. DICTIONARIES")
print("=" * 50)

student = {
    "name": "Emma",
    "age": 22,
    "grades": [85, 90, 78, 92],
    "is_enrolled": True
}

print(f"Student: {student}")
print(f"Name: {student['name']}")
print(f"Average grade: {sum(student['grades']) / len(student['grades']):.1f}")

# Dictionary operations
student["email"] = "emma@email.com"
student.update({"phone": "123-456-7890"})
print(f"Updated student: {student}")

# Dictionary comprehension
word_lengths = {word: len(word) for word in ["python", "java", "javascript"]}
print(f"Word lengths: {word_lengths}")

# ============================================================================
# 6. SETS
# ============================================================================

print("\n" + "=" * 50)
print("6. SETS")
print("=" * 50)

colors1 = {"red", "blue", "green"}
colors2 = {"blue", "yellow", "purple"}

print(f"Colors1: {colors1}")
print(f"Colors2: {colors2}")
print(f"Union: {colors1 | colors2}")
print(f"Intersection: {colors1 & colors2}")
print(f"Difference: {colors1 - colors2}")

# Remove duplicates from list
numbers_with_duplicates = [1, 2, 2, 3, 3, 3, 4, 5]
unique_numbers = list(set(numbers_with_duplicates))
print(f"Original: {numbers_with_duplicates}")
print(f"Unique: {unique_numbers}")
# ============================================================================
# 7. CONTROL STRUCTURES - IF/ELIF/ELSE
# ============================================================================

print("\n" + "=" * 50)
print("7. CONTROL STRUCTURES - CONDITIONALS")
print("=" * 50)

def check_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

test_scores = [95, 87, 73, 65, 45]
for score in test_scores:
    grade = check_grade(score)
    print(f"Score: {score} -> Grade: {grade}")

# Ternary operator
age = 18
status = "Adult" if age >= 18 else "Minor"
print(f"Age: {age} -> Status: {status}")

# ============================================================================
# 8. LOOPS
# ============================================================================

print("\n" + "=" * 50)
print("8. LOOPS")
print("=" * 50)

# For loops
print("For loop with range:")
for i in range(5):
    print(f"  Iteration {i}")

print("\nFor loop with list:")
languages = ["Python", "Java", "C++", "JavaScript"]
for lang in languages:
    print(f"  Language: {lang}")

print("\nFor loop with enumerate:")
for index, lang in enumerate(languages):
    print(f"  {index}: {lang}")

# While loop
print("\nWhile loop:")
count = 0
while count < 3:
    print(f"  Count: {count}")
    count += 1

# Loop control
print("\nLoop control (break and continue):")
for i in range(10):
    if i == 3:
        continue  # Skip 3
    if i == 7:
        break     # Stop at 7
    print(f"  Number: {i}")

# ============================================================================
# 9. FUNCTIONS
# ============================================================================

print("\n" + "=" * 50)
print("9. FUNCTIONS")
print("=" * 50)

# Basic function
def greet(name):
    return f"Hello, {name}!"

# Function with default parameters
def introduce(name, age=25, city="Unknown"):
    return f"I'm {name}, {age} years old, from {city}"

# Function with *args and **kwargs
def flexible_function(*args, **kwargs):
    print(f"  Args: {args}")
    print(f"  Kwargs: {kwargs}")

# Lambda functions
square = lambda x: x**2
add = lambda x, y: x + y

print(greet("Alice"))
print(introduce("Bob"))
print(introduce("Charlie", 30, "New York"))

print("\nFlexible function:")
flexible_function(1, 2, 3, name="Alice", age=25)

print(f"\nLambda functions:")
print(f"Square of 5: {square(5)}")
print(f"Add 3 and 7: {add(3, 7)}")

# Higher-order functions
numbers = [1, 2, 3, 4, 5]
squared_numbers = list(map(square, numbers))
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Original: {numbers}")
print(f"Squared: {squared_numbers}")
print(f"Even: {even_numbers}")

# ============================================================================
# 10. CLASSES AND OBJECTS
# ============================================================================

print("\n" + "=" * 50)
print("10. CLASSES AND OBJECTS")
print("=" * 50)

class Person:
    # Class variable
    species = "Homo sapiens"
    
    def __init__(self, name, age):
        # Instance variables
        self.name = name
        self.age = age
    
    def introduce(self):
        return f"Hi, I'm {self.name} and I'm {self.age} years old"
    
    def have_birthday(self):
        self.age += 1
        return f"Happy birthday! {self.name} is now {self.age}"

# Inheritance
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
        self.grades = []
    
    def add_grade(self, grade):
        self.grades.append(grade)
    
    def get_average(self):
        if self.grades:
            return sum(self.grades) / len(self.grades)
        return 0

# Create objects
person1 = Person("Alice", 25)
student1 = Student("Bob", 20, "S12345")

print(person1.introduce())
print(person1.have_birthday())

student1.add_grade(85)
student1.add_grade(92)
student1.add_grade(78)
print(f"Student: {student1.name}, ID: {student1.student_id}")
print(f"Average grade: {student1.get_average():.1f}")

# ============================================================================
# 11. FILE HANDLING
# ============================================================================

print("\n" + "=" * 50)
print("11. FILE HANDLING")
print("=" * 50)

# Writing to a file
sample_data = ["Line 1: Hello World", "Line 2: Python is awesome", "Line 3: File handling demo"]

try:
    with open("sample.txt", "w") as file:
        for line in sample_data:
            file.write(line + "\n")
    print("File 'sample.txt' created successfully")
    
    # Reading from a file
    with open("sample.txt", "r") as file:
        content = file.read()
        print("File content:")
        print(content)
    
    # Reading line by line
    with open("sample.txt", "r") as file:
        print("Reading line by line:")
        for line_num, line in enumerate(file, 1):
            print(f"  Line {line_num}: {line.strip()}")
            
except FileNotFoundError:
    print("File not found!")
except IOError:
    print("Error reading/writing file!")

# ============================================================================
# 12. EXCEPTION HANDLING
# ============================================================================

print("\n" + "=" * 50)
print("12. EXCEPTION HANDLING")
print("=" * 50)

def safe_divide(a, b):
    try:
        result = a / b
        return f"{a} / {b} = {result}"
    except ZeroDivisionError:
        return "Error: Cannot divide by zero!"
    except TypeError:
        return "Error: Invalid input types!"
    except Exception as e:
        return f"Unexpected error: {e}"
    finally:
        print(f"  Division operation attempted with {a} and {b}")

# Test exception handling
test_cases = [(10, 2), (10, 0), (10, "abc"), (10, 3)]
for a, b in test_cases:
    print(safe_divide(a, b))

# Custom exception
class CustomError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

def validate_age(age):
    if age < 0:
        raise CustomError("Age cannot be negative!")
    if age > 150:
        raise CustomError("Age seems unrealistic!")
    return f"Age {age} is valid"

try:
    print(validate_age(25))
    print(validate_age(-5))
except CustomError as e:
    print(f"Custom error: {e.message}")

# ============================================================================
# 13. MODULES AND PACKAGES
# ============================================================================

print("\n" + "=" * 50)
print("13. MODULES AND PACKAGES")
print("=" * 50)

# Built-in modules
import math
import random
import datetime
from collections import Counter

print(f"Math.pi: {math.pi}")
print(f"Square root of 16: {math.sqrt(16)}")
print(f"Random number (1-10): {random.randint(1, 10)}")
print(f"Current date: {datetime.date.today()}")

# Collections example
text = "hello world hello python world"
word_count = Counter(text.split())
print(f"Word count: {word_count}")

# ============================================================================
# 14. LIST/DICT/SET COMPREHENSIONS
# ============================================================================

print("\n" + "=" * 50)
print("14. COMPREHENSIONS")
print("=" * 50)

# List comprehensions
numbers = range(1, 11)
squares = [x**2 for x in numbers]
even_squares = [x**2 for x in numbers if x % 2 == 0]
print(f"Numbers: {list(numbers)}")
print(f"Squares: {squares}")
print(f"Even squares: {even_squares}")

# Dictionary comprehensions
word_list = ["python", "java", "javascript", "go"]
word_lengths = {word: len(word) for word in word_list}
long_words = {word: len(word) for word in word_list if len(word) > 4}
print(f"Word lengths: {word_lengths}")
print(f"Long words: {long_words}")

# Set comprehensions
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 5]
unique_squares = {x**2 for x in numbers}
print(f"Original with duplicates: {numbers}")
print(f"Unique squares: {unique_squares}")

# ============================================================================
# 15. GENERATORS AND ITERATORS
# ============================================================================

print("\n" + "=" * 50)
print("15. GENERATORS AND ITERATORS")
print("=" * 50)

# Generator function
def fibonacci_generator(n):
    a, b = 0, 1
    count = 0
    while count < n:
        yield a
        a, b = b, a + b
        count += 1

# Generator expression
squares_gen = (x**2 for x in range(5))

print("Fibonacci sequence (first 8 numbers):")
for num in fibonacci_generator(8):
    print(f"  {num}")

print("Squares generator:")
for square in squares_gen:
    print(f"  {square}")

# Iterator protocol
class CountDown:
    def __init__(self, start):
        self.start = start
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.start <= 0:
            raise StopIteration
        self.start -= 1
        return self.start + 1

print("Countdown from 5:")
for num in CountDown(5):
    print(f"  {num}")

# ============================================================================
# 16. DECORATORS
# ============================================================================

print("\n" + "=" * 50)
print("16. DECORATORS")
print("=" * 50)

# Simple decorator
def timer_decorator(func):
    import time
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"  Function {func.__name__} took {end_time - start_time:.4f} seconds")
        return result
    return wrapper

# Decorator with parameters
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@timer_decorator
def slow_function():
    import time
    time.sleep(0.1)
    return "Done!"

@repeat(3)
def say_hello():
    print("  Hello from decorated function!")

print("Testing timer decorator:")
result = slow_function()
print(f"Result: {result}")

print("\nTesting repeat decorator:")
say_hello()

# ============================================================================
# 17. CONTEXT MANAGERS
# ============================================================================

print("\n" + "=" * 50)
print("17. CONTEXT MANAGERS")
print("=" * 50)

# Custom context manager
class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None
    
    def __enter__(self):
        print(f"  Opening file: {self.filename}")
        self.file = open(self.filename, self.mode)
        return self.file
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"  Closing file: {self.filename}")
        if self.file:
            self.file.close()

# Using custom context manager
try:
    with FileManager("test_context.txt", "w") as f:
        f.write("Testing context manager\n")
        f.write("This file will be automatically closed\n")
    
    with FileManager("test_context.txt", "r") as f:
        content = f.read()
        print("File content:")
        print(content)
except Exception as e:
    print(f"Error: {e}")

# ============================================================================
# 18. REGULAR EXPRESSIONS
# ============================================================================

print("\n" + "=" * 50)
print("18. REGULAR EXPRESSIONS")
print("=" * 50)

import re

text = "Contact us at support@email.com or sales@company.org. Phone: 123-456-7890"

# Find email addresses
email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
emails = re.findall(email_pattern, text)
print(f"Found emails: {emails}")

# Find phone numbers
phone_pattern = r'\d{3}-\d{3}-\d{4}'
phones = re.findall(phone_pattern, text)
print(f"Found phones: {phones}")

# Replace text
censored_text = re.sub(r'\b\d{3}-\d{3}-\d{4}\b', '[PHONE-REDACTED]', text)
print(f"Censored text: {censored_text}")

# ============================================================================
# 19. WORKING WITH DATES AND TIMES
# ============================================================================

print("\n" + "=" * 50)
print("19. DATES AND TIMES")
print("=" * 50)

from datetime import datetime, date, time, timedelta

# Current date and time
now = datetime.now()
today = date.today()
current_time = datetime.now().time()

print(f"Current datetime: {now}")
print(f"Today's date: {today}")
print(f"Current time: {current_time}")

# Formatting dates
formatted_date = now.strftime("%Y-%m-%d %H:%M:%S")
print(f"Formatted: {formatted_date}")

# Date arithmetic
tomorrow = today + timedelta(days=1)
last_week = today - timedelta(weeks=1)
print(f"Tomorrow: {tomorrow}")
print(f"Last week: {last_week}")

# Parse date string
date_string = "2025-12-25"
parsed_date = datetime.strptime(date_string, "%Y-%m-%d")
print(f"Parsed date: {parsed_date}")

# ============================================================================
# 20. ADVANCED TOPICS PREVIEW
# ============================================================================

print("\n" + "=" * 50)
print("20. ADVANCED TOPICS PREVIEW")
print("=" * 50)

# Multiple assignment
a, b, c = 1, 2, 3
print(f"Multiple assignment: a={a}, b={b}, c={c}")

# Unpacking
numbers = [1, 2, 3, 4, 5]
first, *middle, last = numbers
print(f"Unpacking: first={first}, middle={middle}, last={last}")

# Enumerate and zip
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
for i, (name, age) in enumerate(zip(names, ages)):
    print(f"  Person {i+1}: {name} is {age} years old")

# Any and all
numbers = [2, 4, 6, 8]
mixed_numbers = [1, 2, 3, 4]
print(f"All even in {numbers}: {all(x % 2 == 0 for x in numbers)}")
print(f"Any even in {mixed_numbers}: {any(x % 2 == 0 for x in mixed_numbers)}")

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("\n" + "=" * 50)
    print("PYTHON CONCEPTS PRACTICE COMPLETED!")
    print("=" * 50)
    print("You've covered:")
    concepts = [
        "Variables and Data Types", "Strings", "Lists", "Tuples", "Dictionaries",
        "Sets", "Control Structures", "Loops", "Functions", "Classes and Objects",
        "File Handling", "Exception Handling", "Modules", "Comprehensions",
        "Generators", "Decorators", "Context Managers", "Regular Expressions",
        "Dates and Times", "Advanced Topics"
    ]
    
    for i, concept in enumerate(concepts, 1):
        print(f"{i:2d}. {concept}")
    
    print(f"\nTotal concepts covered: {len(concepts)}")
    print("Great job practicing Python! 🐍")