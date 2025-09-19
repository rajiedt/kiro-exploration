#!/usr/bin/env python3
"""
Python Practice Exercises - Hands-on problems to reinforce concepts
Complete these exercises to test your understanding!
"""

print("PYTHON PRACTICE EXERCISES")
print("=" * 50)

# ============================================================================
# EXERCISE 1: Basic Calculator
# ============================================================================

def calculator():
    """Create a simple calculator that can add, subtract, multiply, and divide"""
    print("\n1. CALCULATOR EXERCISE")
    print("-" * 30)
    
    # TODO: Implement a calculator function
    # Hint: Use input() to get user input, handle different operations
    
    def add(x, y):
        return x + y
    
    def subtract(x, y):
        return x - y
    
    def multiply(x, y):
        return x * y
    
    def divide(x, y):
        if y != 0:
            return x / y
        else:
            return "Error: Division by zero!"
    
    # Example usage
    print("Example: 10 + 5 =", add(10, 5))
    print("Example: 10 - 5 =", subtract(10, 5))
    print("Example: 10 * 5 =", multiply(10, 5))
    print("Example: 10 / 5 =", divide(10, 5))

# ============================================================================
# EXERCISE 2: Word Counter
# ============================================================================

def word_counter():
    """Count words in a given text"""
    print("\n2. WORD COUNTER EXERCISE")
    print("-" * 30)
    
    sample_text = "Python is a great programming language. Python is easy to learn and Python is powerful."
    
    # TODO: Count how many times each word appears
    # Hint: Use split(), dictionary, and loops
    
    words = sample_text.lower().replace(".", "").split()
    word_count = {}
    
    for word in words:
        word_count[word] = word_count.get(word, 0) + 1
    
    print(f"Text: {sample_text}")
    print("Word counts:")
    for word, count in word_count.items():
        print(f"  '{word}': {count}")

# ============================================================================
# EXERCISE 3: Number Guessing Game
# ============================================================================

def number_guessing_game():
    """Simple number guessing game"""
    print("\n3. NUMBER GUESSING GAME")
    print("-" * 30)
    
    import random
    
    # TODO: Create a number guessing game
    # Generate random number, let user guess, provide hints
    
    secret_number = random.randint(1, 100)
    max_attempts = 7
    
    print(f"I'm thinking of a number between 1 and 100!")
    print(f"You have {max_attempts} attempts to guess it.")
    
    # Simulate a few guesses for demonstration
    guesses = [50, 75, 88, 82, 85, 87, 86]  # Example guesses leading to 86
    
    for attempt, guess in enumerate(guesses[:max_attempts], 1):
        print(f"\nAttempt {attempt}: Guess = {guess}")
        
        if guess == secret_number:
            print(f"🎉 Congratulations! You guessed it in {attempt} attempts!")
            break
        elif guess < secret_number:
            print("Too low! Try higher.")
        else:
            print("Too high! Try lower.")
        
        if attempt == max_attempts:
            print(f"Game over! The number was {secret_number}")
    
    # For this demo, let's set secret_number to 86
    secret_number = 86
    print(f"(Demo: Secret number was {secret_number})")

# ============================================================================
# EXERCISE 4: Student Grade Manager
# ============================================================================

def student_grade_manager():
    """Manage student grades"""
    print("\n4. STUDENT GRADE MANAGER")
    print("-" * 30)
    
    # TODO: Create a system to manage student grades
    # Add students, add grades, calculate averages, find top performers
    
    class GradeManager:
        def __init__(self):
            self.students = {}
        
        def add_student(self, name):
            if name not in self.students:
                self.students[name] = []
                print(f"Added student: {name}")
        
        def add_grade(self, name, grade):
            if name in self.students:
                self.students[name].append(grade)
                print(f"Added grade {grade} for {name}")
        
        def get_average(self, name):
            if name in self.students and self.students[name]:
                return sum(self.students[name]) / len(self.students[name])
            return 0
        
        def get_class_average(self):
            all_grades = []
            for grades in self.students.values():
                all_grades.extend(grades)
            return sum(all_grades) / len(all_grades) if all_grades else 0
        
        def get_top_student(self):
            if not self.students:
                return None
            
            best_student = None
            best_average = 0
            
            for name in self.students:
                avg = self.get_average(name)
                if avg > best_average:
                    best_average = avg
                    best_student = name
            
            return best_student, best_average
    
    # Demo the grade manager
    gm = GradeManager()
    
    # Add students and grades
    students_data = {
        "Alice": [85, 92, 78, 96],
        "Bob": [79, 85, 88, 82],
        "Charlie": [92, 89, 94, 91],
        "Diana": [88, 85, 90, 87]
    }
    
    for name, grades in students_data.items():
        gm.add_student(name)
        for grade in grades:
            gm.add_grade(name, grade)
    
    print("\nStudent Averages:")
    for name in gm.students:
        avg = gm.get_average(name)
        print(f"  {name}: {avg:.1f}")
    
    print(f"\nClass Average: {gm.get_class_average():.1f}")
    
    top_student, top_avg = gm.get_top_student()
    print(f"Top Student: {top_student} with {top_avg:.1f} average")

# ============================================================================
# EXERCISE 5: File Organizer
# ============================================================================

def file_organizer():
    """Organize files by extension"""
    print("\n5. FILE ORGANIZER EXERCISE")
    print("-" * 30)
    
    # TODO: Create a function that organizes files by their extensions
    # Group files by type, count files, show statistics
    
    # Sample file list
    files = [
        "document.pdf", "photo1.jpg", "photo2.png", "script.py",
        "data.csv", "presentation.pptx", "music.mp3", "video.mp4",
        "backup.zip", "readme.txt", "config.json", "style.css"
    ]
    
    def organize_files(file_list):
        organized = {}
        
        for file in file_list:
            if '.' in file:
                extension = file.split('.')[-1].lower()
                if extension not in organized:
                    organized[extension] = []
                organized[extension].append(file)
        
        return organized
    
    organized_files = organize_files(files)
    
    print("File Organization:")
    for ext, file_list in organized_files.items():
        print(f"  .{ext} files ({len(file_list)}):")
        for file in file_list:
            print(f"    - {file}")
    
    print(f"\nTotal files: {len(files)}")
    print(f"File types: {len(organized_files)}")

# ============================================================================
# EXERCISE 6: Password Generator
# ============================================================================

def password_generator():
    """Generate secure passwords"""
    print("\n6. PASSWORD GENERATOR EXERCISE")
    print("-" * 30)
    
    import random
    import string
    
    # TODO: Create a password generator with different options
    # Include uppercase, lowercase, numbers, symbols
    # Allow custom length
    
    def generate_password(length=12, include_uppercase=True, include_lowercase=True, 
                         include_numbers=True, include_symbols=True):
        
        characters = ""
        
        if include_lowercase:
            characters += string.ascii_lowercase
        if include_uppercase:
            characters += string.ascii_uppercase
        if include_numbers:
            characters += string.digits
        if include_symbols:
            characters += "!@#$%^&*"
        
        if not characters:
            return "Error: No character types selected!"
        
        password = ''.join(random.choice(characters) for _ in range(length))
        return password
    
    # Generate different types of passwords
    passwords = [
        ("Simple (letters only)", generate_password(8, True, True, False, False)),
        ("Alphanumeric", generate_password(10, True, True, True, False)),
        ("Strong (all types)", generate_password(12, True, True, True, True)),
        ("Extra strong", generate_password(16, True, True, True, True))
    ]
    
    for desc, pwd in passwords:
        print(f"  {desc}: {pwd}")

# ============================================================================
# RUN ALL EXERCISES
# ============================================================================

if __name__ == "__main__":
    calculator()
    word_counter()
    number_guessing_game()
    student_grade_manager()
    file_organizer()
    password_generator()
    
    print("\n" + "=" * 50)
    print("ALL EXERCISES COMPLETED!")
    print("=" * 50)
    print("Try modifying these exercises or creating your own!")
    print("Challenge yourself with more complex problems! 🚀")