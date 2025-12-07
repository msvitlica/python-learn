"""
Chapter 1 Exercises: Python Basics & Syntax Differences

Complete each exercise below. Run this file with: python chapter_01_exercises.py
"""

# Exercise 1: Hello, Python
# Print "Hello, Python!" to the console
# YOUR CODE HERE

print("Hello, Python!")

# Exercise 2: Variables
# Create variables for your name, age, and whether you like Python (boolean)
# Print them using an f-string
# YOUR CODE HERE

name = "Alice"
age = 30
likes_python = True

# Exercise 3: Simple Math
# Calculate and print each of these operations
# YOUR CODE HERE

a = 10
b = 3
addition = a + b
subtraction = a - b
multiplication = a * b
division = a / b
floor_division = a // b
modulus = a % b
exponentiation = a ** b
print(f"Addition: {addition}")
print(f"Subtraction: {subtraction}")
print(f"Multiplication: {multiplication}")
print(f"Division: {division}")
print(f"Floor Division: {floor_division}")
print(f"Modulus: {modulus}") 

print(f"Exponentiation: {exponentiation}")

# Exercise 4: String Practice
# Create a multi-line string that contains a short poem or message
# Print it
# YOUR CODE HERE


poem = """Roses are red,    
Violets are blue,
Sugar is sweet,
And so are you."""


# Exercise 5: Type Checking
# Use the type() function to check the types of different values
# YOUR CODE HERE

print(type(42))            # int
print(type(3.14))          # float
print(type("Hello"))       # str
print(type(True))          # bool
print(type([1, 2, 3]))    # list
print(type((1, 2, 3)))    # tuple
print(type({"key": "value"}))  # dict
type_set = type({1, 2, 3})  # set
print(type_set)            # set    
type_none = type(None)     # NoneType
print(type_none)          # NoneType    

print(poem)          # Print the poem       
