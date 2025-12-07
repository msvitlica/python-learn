"""
Chapter 10 Exercises: Pythonic Patterns

Complete each exercise below. Run this file with: python chapter_10_exercises.py
"""

# Exercise 1: Refactor to Pythonic
# Refactor the given code
items = [1, 3, 6, 8, 2, 10, 4]

# Not Pythonic - refactor this:
result = []
for i in range(len(items)):
    if items[i] > 5:
        result.append(items[i] * 2)

# YOUR PYTHONIC VERSION HERE


# Exercise 2: Use enumerate and zip
# Combine two lists into a dictionary
keys = ["name", "age", "city"]
values = ["Alice", 30, "NYC"]

# YOUR CODE HERE


# Exercise 3: Context Manager
# Create a context manager using contextlib
from contextlib import contextmanager

# YOUR CODE HERE


# Exercise 4: Generator
# Write a generator for even numbers
# YOUR CODE HERE


# Exercise 5: Decorator
# Write a decorator that prints function arguments
from functools import wraps

# YOUR CODE HERE


# Exercise 6: Type Hints
# Add type hints to this function
def calculate_stats(numbers):
    return {
        "mean": sum(numbers) / len(numbers),
        "max": max(numbers),
        "min": min(numbers)
    }

# YOUR TYPED VERSION HERE
