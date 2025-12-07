# Chapter 5: Functions & Lambda

## Basic Function Syntax

```python
# Basic function
def greet(name):
    return f"Hello, {name}!"

result = greet("Alice")

# No return statement returns None
def print_message(msg):
    print(msg)
    # Implicitly returns None

# Multiple return values (actually returns a tuple)
def get_user():
    return "Alice", 30, "Engineer"

name, age, job = get_user()  # Unpack

# Early return
def is_adult(age):
    if age >= 18:
        return True
    return False

# Simplified
def is_adult(age):
    return age >= 18
```

**C# comparison:**
```csharp
// C#
public string Greet(string name) {
    return $"Hello, {name}!";
}

public void PrintMessage(string msg) {
    Console.WriteLine(msg);
}

public (string Name, int Age, string Job) GetUser() {
    return ("Alice", 30, "Engineer");
}

var (name, age, job) = GetUser();
```

## Type Hints

```python
# Function with type hints
def greet(name: str) -> str:
    return f"Hello, {name}!"

def add(a: int, b: int) -> int:
    return a + b

# Optional return type
from typing import Optional

def find_user(user_id: int) -> Optional[str]:
    if user_id == 1:
        return "Alice"
    return None

# Multiple return values with type hints
def get_user() -> tuple[str, int, str]:
    return "Alice", 30, "Engineer"

# Or use NamedTuple for clarity
from typing import NamedTuple

class User(NamedTuple):
    name: str
    age: int
    job: str

def get_user() -> User:
    return User("Alice", 30, "Engineer")
```

## Default Parameters

```python
# Default parameter values
def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"

print(greet("Alice"))              # Hello, Alice!
print(greet("Bob", "Hi"))          # Hi, Bob!
print(greet("Charlie", greeting="Hey"))  # Named argument

# Multiple defaults
def create_user(name: str, age: int = 18, active: bool = True):
    return {"name": name, "age": age, "active": active}

# IMPORTANT: Default values are evaluated once at function definition!
def append_to(item, target=[]):  # DANGER!
    target.append(item)
    return target

print(append_to(1))  # [1]
print(append_to(2))  # [1, 2] - Same list!

# Correct way:
def append_to(item, target=None):
    if target is None:
        target = []
    target.append(item)
    return target
```

**C# comparison:**
```csharp
// C#
public string Greet(string name, string greeting = "Hello") {
    return $"{greeting}, {name}!";
}

Greet("Alice");
Greet("Bob", "Hi");
Greet("Charlie", greeting: "Hey");  // Named argument
```

## Variable Arguments

```python
# *args - variable positional arguments (tuple)
def sum_all(*args):
    return sum(args)

print(sum_all(1, 2, 3))        # 6
print(sum_all(1, 2, 3, 4, 5))  # 15

# With type hints
def sum_all(*args: int) -> int:
    return sum(args)

# **kwargs - variable keyword arguments (dict)
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=30, city="NYC")

# Combine positional, *args, **kwargs
def complex_function(required, *args, optional=None, **kwargs):
    print(f"Required: {required}")
    print(f"Args: {args}")
    print(f"Optional: {optional}")
    print(f"Kwargs: {kwargs}")

complex_function(1, 2, 3, optional="test", extra="data")
# Required: 1
# Args: (2, 3)
# Optional: test
# Kwargs: {'extra': 'data'}

# Unpacking arguments
def add(a, b, c):
    return a + b + c

numbers = [1, 2, 3]
result = add(*numbers)  # Unpacks list as arguments

person = {"name": "Alice", "age": 30}
def greet(name, age):
    print(f"{name} is {age}")

greet(**person)  # Unpacks dict as keyword arguments
```

**C# comparison:**
```csharp
// C#
public int SumAll(params int[] args) {
    return args.Sum();
}

SumAll(1, 2, 3);
SumAll(1, 2, 3, 4, 5);

// C# doesn't have direct **kwargs equivalent
// Closest is Dictionary<string, object>
```

## Keyword-Only Arguments

```python
# Force keyword arguments with *
def create_user(name, *, age, email):
    # age and email MUST be passed as keyword arguments
    return {"name": name, "age": age, "email": email}

# This works:
create_user("Alice", age=30, email="alice@example.com")

# This fails:
# create_user("Alice", 30, "alice@example.com")  # TypeError

# Useful for clarity with many parameters
def connect(host, port, *, timeout=30, retries=3, ssl=True):
    pass

connect("localhost", 8080, timeout=60, ssl=False)
```

## Lambda Functions

Anonymous functions (like C# lambda expressions).

```python
# Basic lambda
square = lambda x: x**2
print(square(5))  # 25

# Lambda with multiple arguments
add = lambda a, b: a + b
print(add(3, 4))  # 7

# Common use: as argument to functions
numbers = [1, 2, 3, 4, 5]

# map - apply function to each element
squared = list(map(lambda x: x**2, numbers))
# [1, 4, 9, 16, 25]

# filter - keep elements where function returns True
evens = list(filter(lambda x: x % 2 == 0, numbers))
# [2, 4]

# sorted with key
words = ["apple", "pie", "zoo", "a"]
sorted_by_length = sorted(words, key=lambda w: len(w))
# ['a', 'pie', 'zoo', 'apple']

people = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 35}
]
sorted_by_age = sorted(people, key=lambda p: p["age"])

# Note: List comprehensions are often more Pythonic than map/filter
squared = [x**2 for x in numbers]  # Preferred
evens = [x for x in numbers if x % 2 == 0]  # Preferred
```

**C# comparison:**
```csharp
// C#
Func<int, int> square = x => x * x;
Console.WriteLine(square(5));

var numbers = new[] { 1, 2, 3, 4, 5 };

var squared = numbers.Select(x => x * x).ToList();
var evens = numbers.Where(x => x % 2 == 0).ToList();

var sortedByLength = words.OrderBy(w => w.Length).ToList();
var sortedByAge = people.OrderBy(p => p.Age).ToList();
```

## Higher-Order Functions

Functions that take or return functions.

```python
# Function returning a function
def make_multiplier(n):
    def multiplier(x):
        return x * n
    return multiplier

times_3 = make_multiplier(3)
print(times_3(10))  # 30

times_5 = make_multiplier(5)
print(times_5(10))  # 50

# Function taking a function
def apply_operation(x, y, operation):
    return operation(x, y)

result = apply_operation(5, 3, lambda a, b: a + b)  # 8
result = apply_operation(5, 3, lambda a, b: a * b)  # 15
```

## Recursion

```python
# Basic recursion
def factorial(n: int) -> int:
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))  # 120

# Fibonacci
def fibonacci(n: int) -> int:
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# Note: Python has a default recursion limit (usually 1000)
import sys
print(sys.getrecursionlimit())  # 1000
```

## Scope and Closures

```python
# Local vs Global
x = 10  # Global

def function():
    x = 5  # Local (shadows global)
    print(x)  # 5

function()
print(x)  # 10

# Modify global variable
count = 0

def increment():
    global count
    count += 1

increment()
print(count)  # 1

# Closures (accessing outer scope)
def outer():
    x = 10

    def inner():
        print(x)  # Can access x from outer scope

    return inner

func = outer()
func()  # 10

# Modify variable in outer scope (not global)
def outer():
    x = 10

    def inner():
        nonlocal x
        x += 1
        print(x)

    return inner

func = outer()
func()  # 11
func()  # 12
```

## Docstrings

Python's standard for documentation.

```python
def calculate_area(radius: float) -> float:
    """
    Calculate the area of a circle.

    Args:
        radius: The radius of the circle

    Returns:
        The area of the circle

    Raises:
        ValueError: If radius is negative
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    return 3.14159 * radius ** 2

# Access docstring
print(calculate_area.__doc__)

# Use help()
help(calculate_area)
```

## Exercises

Create a file `chapter_05_exercises.py`:

### Exercise 1: Basic Function
Write a function that takes a temperature in Celsius and converts it to Fahrenheit.
Formula: F = C * 9/5 + 32

### Exercise 2: Default Parameters
Write a function `greet_user(name, greeting="Hello", punctuation="!")` that uses defaults.

### Exercise 3: Variable Arguments
Write a function that takes any number of numbers and returns their average.

### Exercise 4: Lambda & Sorting
Given a list of tuples: `[("Alice", 30), ("Bob", 25), ("Charlie", 35)]`
- Sort by age using lambda
- Sort by name using lambda

### Exercise 5: Higher-Order Function
Write a function `apply_twice(func, value)` that applies a function to a value twice.
Example: `apply_twice(lambda x: x * 2, 5)` returns 20

### Exercise 6: Recursion
Write a recursive function to calculate the sum of digits of a number.
Example: sum_digits(123) returns 6

### Exercise 7: Closure
Write a function `make_counter()` that returns a counter function. Each call to the counter increments and returns the count.

### Exercise 8: Filtering with Lambda
Given `numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`, use filter and lambda to:
- Get numbers greater than 5
- Get numbers divisible by 3

## Key Takeaways

1. Functions are defined with `def`, no return type in signature (use type hints)
2. Multiple return values return a tuple (can unpack)
3. Default parameters must come after non-default parameters
4. `*args` for variable positional, `**kwargs` for variable keyword arguments
5. Lambda functions are single-expression anonymous functions
6. Use `global` to modify global variables, `nonlocal` for outer scope
7. Docstrings use triple quotes and appear first in function
8. List comprehensions often preferred over map/filter
9. Functions are first-class objects (can be passed, returned, assigned)

Next: Chapter 6 - Classes & OOP
