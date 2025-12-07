# Chapter 10: Pythonic Patterns & Best Practices

## The Zen of Python

```python
import this
```

Key principles:
- **Explicit is better than implicit**
- **Readability counts**
- **Simple is better than complex**
- **There should be one obvious way to do it**

## Pythonic vs Non-Pythonic

### 1. Iteration

```python
# Not Pythonic (C-style)
items = ['a', 'b', 'c']
for i in range(len(items)):
    print(items[i])

# Pythonic
for item in items:
    print(item)

# With index (use enumerate)
for i, item in enumerate(items):
    print(f"{i}: {item}")

# Iterate two lists together (use zip)
names = ['Alice', 'Bob']
ages = [30, 25]

# Not Pythonic
for i in range(len(names)):
    print(f"{names[i]} is {ages[i]}")

# Pythonic
for name, age in zip(names, ages):
    print(f"{name} is {age}")
```

### 2. List Building

```python
# Not Pythonic
squares = []
for x in range(10):
    squares.append(x**2)

# Pythonic (list comprehension)
squares = [x**2 for x in range(10)]

# With condition
evens = [x for x in range(10) if x % 2 == 0]

# Dictionary comprehension
square_dict = {x: x**2 for x in range(5)}
```

### 3. Checking if Collection is Empty

```python
# Not Pythonic
if len(items) == 0:
    print("Empty")

# Pythonic (truthy/falsy)
if not items:
    print("Empty")

if items:
    print("Has items")
```

### 4. Swapping Variables

```python
# Not Pythonic
temp = a
a = b
b = temp

# Pythonic (tuple unpacking)
a, b = b, a
```

### 5. String Concatenation

```python
# Not Pythonic
result = ""
for s in strings:
    result += s  # Creates new string each time

# Pythonic
result = "".join(strings)

# For paths
import os
path = os.path.join("folder", "subfolder", "file.txt")

# Or better (modern)
from pathlib import Path
path = Path("folder") / "subfolder" / "file.txt"
```

## EAFP vs LBYL

**EAFP**: "Easier to Ask for Forgiveness than Permission"
**LBYL**: "Look Before You Leap"

```python
# LBYL (C# style)
if key in my_dict:
    value = my_dict[key]
else:
    value = default

# EAFP (Pythonic)
try:
    value = my_dict[key]
except KeyError:
    value = default

# Even better: use dict.get()
value = my_dict.get(key, default)

# File example
# LBYL
import os
if os.path.exists("file.txt"):
    with open("file.txt") as f:
        data = f.read()

# EAFP (better - handles race conditions)
try:
    with open("file.txt") as f:
        data = f.read()
except FileNotFoundError:
    data = ""
```

## Unpacking and Destructuring

```python
# Basic unpacking
a, b = (1, 2)
x, y, z = [1, 2, 3]

# Skip values with _
first, _, third = (1, 2, 3)

# Extended unpacking (Python 3)
first, *middle, last = [1, 2, 3, 4, 5]
# first = 1, middle = [2, 3, 4], last = 5

# Swap values
a, b = b, a

# Function return values
def get_user():
    return "Alice", 30, "Engineer"

name, age, job = get_user()

# Dictionary unpacking
person = {"name": "Alice", "age": 30}

# As function arguments
def greet(name, age):
    print(f"{name} is {age}")

greet(**person)  # Unpacks dict as keyword args

# Merging dictionaries (Python 3.9+)
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged = {**dict1, **dict2}
# or
merged = dict1 | dict2
```

## Default Values and None

```python
# Not Pythonic
def function(value=None):
    if value is None:
        value = []
    # ...

# Pythonic
def function(value=None):
    value = value or []
    # But be careful! This fails if value is 0 or ""

# Better for optional parameters
def function(value=None):
    if value is None:
        value = []

# Or use default in parameter (for immutable defaults only!)
def function(items=None):
    items = items if items is not None else []
```

## Using get() and setdefault()

```python
# Dictionary access
d = {"a": 1, "b": 2}

# Not Pythonic
if "c" in d:
    value = d["c"]
else:
    value = 0

# Pythonic
value = d.get("c", 0)

# Set default if not exists
d.setdefault("c", 0)  # Returns 0, adds to dict if not present

# defaultdict (collections)
from collections import defaultdict

counts = defaultdict(int)  # Default value is 0
counts["a"] += 1  # No KeyError!

# Counter
from collections import Counter
words = ["apple", "banana", "apple"]
counts = Counter(words)  # {'apple': 2, 'banana': 1}
```

## Enumerate and Zip

```python
# enumerate - get index and value
items = ["a", "b", "c"]
for i, item in enumerate(items):
    print(f"{i}: {item}")

# Start at 1
for i, item in enumerate(items, start=1):
    print(f"{i}: {item}")

# zip - iterate multiple sequences
names = ["Alice", "Bob", "Charlie"]
ages = [30, 25, 35]
cities = ["NYC", "LA", "Chicago"]

for name, age, city in zip(names, ages, cities):
    print(f"{name}, {age}, {city}")

# zip stops at shortest sequence
# Use zip_longest for different behavior
from itertools import zip_longest

for name, age in zip_longest(names, ages, fillvalue="N/A"):
    print(name, age)
```

## Any and All

```python
# any() - True if any element is truthy
numbers = [0, 1, 2, 3]
has_nonzero = any(numbers)  # True

# all() - True if all elements are truthy
has_all_nonzero = all(numbers)  # False

# With generator expression
numbers = [1, 2, 3, 4, 5]
has_even = any(x % 2 == 0 for x in numbers)  # True
all_positive = all(x > 0 for x in numbers)   # True
```

## Chain Operations

```python
# String methods chain
text = "  Hello World  "
result = text.strip().lower().replace("world", "python")

# List operations
numbers = [1, 2, 3, 4, 5]
result = sorted(filter(lambda x: x % 2 == 0, numbers))

# Better with comprehension
result = sorted([x for x in numbers if x % 2 == 0])
```

## Context Managers for Resource Management

```python
# Always use with for files
with open("file.txt") as f:
    data = f.read()

# Multiple context managers
with open("in.txt") as infile, open("out.txt", "w") as outfile:
    outfile.write(infile.read())

# Custom context managers
from contextlib import contextmanager

@contextmanager
def timing():
    import time
    start = time.time()
    yield
    end = time.time()
    print(f"Time: {end - start}")

with timing():
    # Code to time
    sum(range(1000000))
```

## Generator Expressions vs List Comprehensions

```python
# List comprehension - creates list in memory
squares_list = [x**2 for x in range(1000000)]

# Generator expression - lazy evaluation
squares_gen = (x**2 for x in range(1000000))

# Use generators for large sequences
total = sum(x**2 for x in range(1000000))  # Memory efficient

# Generator function
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

for num in fibonacci(10):
    print(num)
```

## Useful Built-in Functions

```python
# map - apply function to each element
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))

# But list comprehension is often more readable
squared = [x**2 for x in numbers]

# filter - keep elements where function returns True
evens = list(filter(lambda x: x % 2 == 0, numbers))

# But again, comprehension is clearer
evens = [x for x in numbers if x % 2 == 0]

# reduce - accumulate values
from functools import reduce
total = reduce(lambda x, y: x + y, numbers)

# But sum() is clearer for addition
total = sum(numbers)

# sorted - sort any iterable
sorted_list = sorted([3, 1, 4, 1, 5, 9])
sorted_by_length = sorted(words, key=len)
sorted_desc = sorted(numbers, reverse=True)

# reversed - reverse any sequence
for item in reversed([1, 2, 3]):
    print(item)
```

## Using itertools

```python
from itertools import (
    chain, combinations, permutations,
    groupby, islice, cycle, repeat
)

# chain - combine multiple iterables
combined = list(chain([1, 2], [3, 4], [5, 6]))
# [1, 2, 3, 4, 5, 6]

# combinations
combos = list(combinations([1, 2, 3], 2))
# [(1, 2), (1, 3), (2, 3)]

# permutations
perms = list(permutations([1, 2, 3], 2))
# [(1, 2), (1, 3), (2, 1), (2, 3), (3, 1), (3, 2)]

# groupby - group consecutive equal elements
data = [1, 1, 2, 2, 2, 3, 3, 1]
for key, group in groupby(data):
    print(key, list(group))
# 1 [1, 1]
# 2 [2, 2, 2]
# 3 [3, 3]
# 1 [1]

# islice - slice an iterator
from itertools import count, islice
first_10 = list(islice(count(), 10))  # [0, 1, 2, ..., 9]
```

## Decorators (Basics)

```python
# Simple decorator
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before")
        result = func(*args, **kwargs)
        print("After")
        return result
    return wrapper

@my_decorator
def say_hello(name):
    print(f"Hello, {name}")

say_hello("Alice")
# Before
# Hello, Alice
# After

# Practical examples
# Timer decorator
import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end-start:.2f}s")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(1)

# Memoization
from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
```

## Common Patterns

### Singleton Pattern
```python
class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
```

### Factory Pattern
```python
class Animal:
    @staticmethod
    def create(animal_type):
        if animal_type == "dog":
            return Dog()
        elif animal_type == "cat":
            return Cat()
        raise ValueError(f"Unknown animal type: {animal_type}")
```

### Context Manager Pattern
```python
class DatabaseConnection:
    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.disconnect()

with DatabaseConnection() as db:
    db.query()
```

## Code Style (PEP 8)

```python
# Naming conventions
variable_name = 1        # snake_case
CONSTANT_NAME = 1        # UPPER_CASE
class_name = MyClass     # PascalCase
function_name()          # snake_case

# Line length: max 79 characters
# Indentation: 4 spaces (not tabs)

# Imports
import os                # Standard library
import sys

import requests          # Third-party

from myapp import utils  # Local

# Whitespace
# Good
spam(ham[1], {eggs: 2})
if x == 4:
    print(x, y)

# Bad
spam( ham[ 1 ], { eggs: 2 } )
if x == 4 :
    print( x , y )

# String quotes: choose one style and stick to it
name = "Alice"  # or 'Alice'
```

## Type Hints (Modern Python)

```python
from typing import List, Dict, Optional, Union, Callable

def greet(name: str) -> str:
    return f"Hello, {name}"

def process_items(items: List[int]) -> int:
    return sum(items)

def get_user(user_id: int) -> Optional[Dict[str, str]]:
    if user_id == 1:
        return {"name": "Alice", "email": "alice@example.com"}
    return None

def apply(func: Callable[[int], int], value: int) -> int:
    return func(value)

# Modern Python 3.10+
def process(items: list[int]) -> int:
    return sum(items)

def get_user(user_id: int) -> dict[str, str] | None:
    pass
```

## Exercises

Create a file `chapter_10_exercises.py`:

### Exercise 1: Refactor to Pythonic
Refactor this code to be more Pythonic:
```python
# Given code
result = []
for i in range(len(items)):
    if items[i] > 5:
        result.append(items[i] * 2)
```

### Exercise 2: Use enumerate and zip
Combine two lists of equal length into a dictionary using enumerate and/or zip.

### Exercise 3: Context Manager
Create a context manager that prints "Starting" on entry and "Finished" on exit.

### Exercise 4: Generator
Write a generator function that yields even numbers up to n.

### Exercise 5: Decorator
Write a decorator that prints the arguments passed to a function.

### Exercise 6: Type Hints
Add type hints to this function:
```python
def calculate_stats(numbers):
    return {
        "mean": sum(numbers) / len(numbers),
        "max": max(numbers),
        "min": min(numbers)
    }
```

## Key Takeaways

1. Use list/dict comprehensions instead of loops
2. Prefer EAFP over LBYL
3. Use `with` for resource management
4. Use `enumerate()` and `zip()` for iteration
5. Empty sequences are falsy
6. Use tuple unpacking for swapping
7. Use `any()` and `all()` for boolean checks
8. Generator expressions for large sequences
9. Follow PEP 8 style guide
10. Add type hints for clarity

Congratulations! You've completed the Python fundamentals course. You should now be comfortable with Python syntax and ready to build real projects.
