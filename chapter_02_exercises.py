"""
Chapter 2 Exercises: Variables, Types & Type Hints

Complete each exercise below. Run this file with: python chapter_02_exercises.py
"""

# Exercise 1: Type Exploration
# Create variables of each basic type and print their types
# YOUR CODE HERE

integrer_var = 42
float_var = 3.14
string_var = "Hello, World!"
boolean_var = True
none_var = None 
print(type(integrer_var))  # int
print(type(float_var))     # float
print(type(string_var))    # str
print(type(boolean_var))   # bool
print(type(none_var))      # NoneType

# Exercise 2: Type Conversion
# Follow the instructions in the comments
# YOUR CODE HERE

#- Create a string "42" and convert it to an integer
#- Create an integer 100 and convert it to a string
#- Create a float 3.14159 and convert it to an integer (note what happens!)
#- Try converting "hello" to an integer - what happens?

str_num = "42"
int_num = int(str_num)
print(int_num)  # 42

int_val = 101
str_val = str(int_val)
print(str_val)  # "101"

float_val = 3.14159
int_from_float = int(float_val)
print(int_from_float)  # 3

hello_str = "hello"
#int_from_hello = int(hello_str)  # This will raise a ValueError




# Exercise 3: String Manipulation
# Create a variable with your full name and perform various operations
# YOUR CODE HERE

full_name = "Milan Svitlica"
upper_name = full_name.upper()
lower_name = full_name.lower()
name_length = len(full_name)
first_name = full_name.split()[0]   
print(f"Uppercase: {upper_name}")
print(f"Lowercase: {lower_name}")
print(f"Length: {name_length}")
print(f"First Name: {first_name}")



# Exercise 4: Type Hints
# Write a function with type hints that takes two integers and returns their sum
# YOUR CODE HERE

def add_numbers(a: int, b: int) -> int:
    return a + b

# Exercise 5: Truthy/Falsy
# Test various values and print whether they are truthy or falsy
# YOUR CODE HERE

test_values = [0, 1, "", "Hello", [], [1, 2], None, True, False]
for value in test_values:
    if value:
        print(f"{value!r} is Truthy")
    else:
        print(f"{value!r} is Falsy")

# Exercise 6: None Handling
# Write a function that handles optional parameters
from typing import Optional

def greet(name: Optional[str] = None) -> str:
    if name is None:
        return "Hello, Guest!"
    else:
        return f"Hello, {name}!"
# YOUR CODE HERE
