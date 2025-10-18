#!/usr/bin/env python3
"""
Python Practice Problems Solutions
A collection of basic Python exercises covering variables, data structures, functions, and more.
"""

# ============================================================================
# TASK 1: Variables and Report Card
# ============================================================================

print("=" * 50)
print("TASK 1: Student Report Card")
print("=" * 50)

# Creating variables for student information
name = "Alex Johnson"
roll_no = "CS2024001"
subject = "Computer Science"
marks = 87.456

# Displaying in report card style with proper formatting
print(f"┌{'─' * 40}┐")
print(f"│{'STUDENT REPORT CARD':^40}│")
print(f"├{'─' * 40}┤")
print(f"│ Name: {name:<32}│")
print(f"│ Roll No: {roll_no:<30}│")
print(f"│ Subject: {subject:<30}│")
print(f"│ Marks: {marks:.2f}{'':<28}│")
print(f"└{'─' * 40}┘")

print()

# ============================================================================
# TASK 2: Student List Management
# ============================================================================

print("=" * 50)
print("TASK 2: Student List Management")
print("=" * 50)

# Initial list of 5 students
students = ["Emma Wilson", "David Chen", "Sarah Martinez", "Michael Brown", "Lisa Anderson"]

print("Original student list:")
for i, student in enumerate(students, 1):
    print(f"{i}. {student}")

# Adding a new student (simulating user input)
new_student = "John Smith"  # In real scenario, this would be input("Enter new student name: ")
students.append(new_student)

print(f"\nAfter adding '{new_student}':")
for i, student in enumerate(students, 1):
    print(f"{i}. {student}")

# Sorting alphabetically
students.sort()
print("\nSorted alphabetically:")
for i, student in enumerate(students, 1):
    print(f"{i}. {student}")

# Displaying first 3 students
print("\nFirst 3 students:")
top_three = students[:3]
for i, student in enumerate(top_three, 1):
    print(f"{i}. {student}")

print()

# ============================================================================
# TASK 3: Tuples and Sets
# ============================================================================

print("=" * 50)
print("TASK 3: Working with Tuples and Sets")
print("=" * 50)

# Creating tuple of course codes
course_codes = ("CS101", "AI202", "CS101", "DS305")
print(f"Original tuple: {course_codes}")

# Converting to set to get unique courses
unique_courses = set(course_codes)
print(f"Unique courses: {unique_courses}")

# Counting unique courses
unique_count = len(unique_courses)
print(f"Total unique courses: {unique_count}")

# Demonstrating tuple immutability
print("\nTrying to modify tuple (this will cause an error):")
try:
    course_codes[0] = "MATH101"  # This will fail
except TypeError as e:
    print(f"Error: {e}")
    print("Tuples are immutable and cannot be modified!")

print()

# ============================================================================
# TASK 4: Library Management with Dictionaries
# ============================================================================

print("=" * 50)
print("TASK 4: Library Book Management")
print("=" * 50)

# Creating first book
book1 = {
    "title": "Python Programming",
    "author": "Dr. Sarah Lee",
    "copies": 5,
    "issued": 2
}

# Creating library dictionary
library = {"book1": book1}

# Adding two more books
book2 = {
    "title": "Data Structures",
    "author": "Prof. Mike Johnson",
    "copies": 3,
    "issued": 1
}

book3 = {
    "title": "Machine Learning Basics",
    "author": "Dr. Emily Davis",
    "copies": 4,
    "issued": 3
}

library["book2"] = book2
library["book3"] = book3

# Displaying all books in tabular form
print("Library Books:")
print("-" * 80)
print(f"{'Book ID':<8} {'Title':<25} {'Author':<20} {'Copies':<8} {'Issued':<8}")
print("-" * 80)

for book_id, book_info in library.items():
    print(f"{book_id:<8} {book_info['title']:<25} {book_info['author']:<20} "
          f"{book_info['copies']:<8} {book_info['issued']:<8}")

# Incrementing issued count for one book
print(f"\nBefore: Book1 issued count = {library['book1']['issued']}")
library['book1']['issued'] += 1
print(f"After: Book1 issued count = {library['book1']['issued']}")

print()

# ============================================================================
# TASK 5: List Processing Functions
# ============================================================================

print("=" * 50)
print("TASK 5: List Processing Functions")
print("=" * 50)

def even_count(lst):
    """Count the number of even numbers in a list."""
    count = 0
    for num in lst:
        if num % 2 == 0:
            count += 1
    return count

def max_min(lst):
    """Find the largest and smallest numbers in a list."""
    if not lst:
        return None, None
    return max(lst), min(lst)

def average(lst):
    """Calculate the mean value of a list."""
    if not lst:
        return 0
    return sum(lst) / len(lst)

# Test data
test_numbers = [10, 15, 22, 45, 30, 60]

print(f"Test list: {test_numbers}")
print(f"Even numbers count: {even_count(test_numbers)}")
print(f"Maximum: {max_min(test_numbers)[0]}, Minimum: {max_min(test_numbers)[1]}")
print(f"Average: {average(test_numbers):.2f}")

print()

# ============================================================================
# TASK 6: Student Grading System
# ============================================================================

print("=" * 50)
print("TASK 6: Student Grading System")
print("=" * 50)

def calculate_grade(marks):
    """Calculate grade based on average marks."""
    avg = sum(marks) / len(marks)
    if avg >= 90:
        return 'A'
    elif avg >= 80:
        return 'B'
    elif avg >= 70:
        return 'C'
    else:
        return 'F'

# Student dictionary with marks
students_grades = {
    "Alice": [85, 92, 78],
    "Bob": [76, 88, 82],
    "Charlie": [95, 89, 91],
    "Diana": [68, 72, 75]
}

# Calculate grades and display results
print("Student Grade Report:")
print("-" * 50)
print(f"{'Name':<12} {'Marks':<20} {'Average':<10} {'Grade':<6}")
print("-" * 50)

all_averages = []
for name, marks in students_grades.items():
    avg = sum(marks) / len(marks)
    grade = calculate_grade(marks)
    all_averages.append(avg)
    print(f"{name:<12} {str(marks):<20} {avg:<10.2f} {grade:<6}")

# Class statistics
class_avg = sum(all_averages) / len(all_averages)
highest_avg = max(all_averages)
highest_student = [name for name, marks in students_grades.items() 
                   if sum(marks) / len(marks) == highest_avg][0]

print("-" * 50)
print(f"Class Average: {class_avg:.2f}")
print(f"Highest Grade Achiever: {highest_student} ({highest_avg:.2f})")

print()

# ============================================================================
# TASK 7: Lambda Functions for Basic Operations
# ============================================================================

print("=" * 50)
print("TASK 7: Lambda Functions Calculator")
print("=" * 50)

# Lambda functions for basic operations
add = lambda x, y: x + y
subtract = lambda x, y: x - y
multiply = lambda x, y: x * y

# Simulating user input (in real scenario, use input() function)
print("Calculator Demo (using sample numbers):")
num1 = 15
num2 = 7
operation = "+"

print(f"Number 1: {num1}")
print(f"Number 2: {num2}")
print(f"Operation: {operation}")

# Execute the operation
if operation == "+":
    result = add(num1, num2)
elif operation == "-":
    result = subtract(num1, num2)
elif operation == "*":
    result = multiply(num1, num2)
else:
    result = "Invalid operation"

print(f"Result: {num1} {operation} {num2} = {result}")

print()

# ============================================================================
# TASK 8: Map Function with Lambda
# ============================================================================

print("=" * 50)
print("TASK 8: Map Function with Lambda")
print("=" * 50)

# Original marks
marks = [45, 67, 80, 90, 56]
print(f"Original marks: {marks}")

# Using map with lambda to increase each mark by 5%
increase_by_5_percent = lambda mark: mark * 1.05
updated_marks = list(map(increase_by_5_percent, marks))

print(f"Updated marks (+5%): {[round(mark, 2) for mark in updated_marks]}")

# Alternative way to show the calculation
print("\nDetailed calculation:")
for i, (original, updated) in enumerate(zip(marks, updated_marks), 1):
    print(f"Mark {i}: {original} → {updated:.2f}")

print()
print("=" * 50)
print("All tasks completed successfully!")
print("=" * 50)