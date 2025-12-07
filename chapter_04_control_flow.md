# Chapter 4: Control Flow & Comprehensions

## If/Else Statements

```python
# Basic if/else (no parentheses, no braces!)
age = 18

if age >= 18:
    print("Adult")
else:
    print("Minor")

# If/elif/else
score = 85

if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
else:
    print("F")

# Truthy/Falsy (like JavaScript)
name = "Alice"
if name:  # Non-empty string is truthy
    print(f"Hello, {name}")

items = []
if not items:  # Empty list is falsy
    print("No items")

# Inline if (ternary operator)
age = 18
status = "Adult" if age >= 18 else "Minor"

# Multiple conditions
x = 5
if x > 0 and x < 10:
    print("Single digit")

# Pythonic range check
if 0 < x < 10:  # Can chain comparisons!
    print("Single digit")

# Or operator
role = "admin"
if role == "admin" or role == "moderator":
    print("Has permissions")

# Better: use 'in'
if role in ["admin", "moderator"]:
    print("Has permissions")
```

**C# comparison:**
```csharp
// C#
int age = 18;

if (age >= 18) {
    Console.WriteLine("Adult");
} else {
    Console.WriteLine("Minor");
}

// Ternary
var status = age >= 18 ? "Adult" : "Minor";

// Range check
if (x > 0 && x < 10) { }

// Contains check
if (new[] { "admin", "moderator" }.Contains(role)) { }
```

## Match Statement (Python 3.10+)

Python's equivalent of C# switch (but more powerful!)

```python
# Basic match
command = "start"

match command:
    case "start":
        print("Starting...")
    case "stop":
        print("Stopping...")
    case "pause":
        print("Pausing...")
    case _:  # Default case
        print("Unknown command")

# Pattern matching with values
point = (0, 0)

match point:
    case (0, 0):
        print("Origin")
    case (0, y):
        print(f"On Y-axis at {y}")
    case (x, 0):
        print(f"On X-axis at {x}")
    case (x, y):
        print(f"At ({x}, {y})")

# Match with conditions (guards)
match point:
    case (x, y) if x == y:
        print("On diagonal")
    case (x, y) if x > 0 and y > 0:
        print("First quadrant")
    case _:
        print("Other")
```

**C# comparison:**
```csharp
// C# switch expression (C# 8+)
var result = command switch {
    "start" => "Starting...",
    "stop" => "Stopping...",
    "pause" => "Pausing...",
    _ => "Unknown command"
};

// Pattern matching (C# 9+)
var message = point switch {
    (0, 0) => "Origin",
    (0, var y) => $"On Y-axis at {y}",
    (var x, 0) => $"On X-axis at {x}",
    (var x, var y) => $"At ({x}, {y})"
};
```

## For Loops

```python
# Iterate over a sequence
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Range (like C# Enumerable.Range)
for i in range(5):  # 0 to 4
    print(i)

for i in range(1, 6):  # 1 to 5
    print(i)

for i in range(0, 10, 2):  # 0, 2, 4, 6, 8 (step=2)
    print(i)

# Enumerate (get index and value)
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Start enumerate at 1
for index, fruit in enumerate(fruits, start=1):
    print(f"{index}: {fruit}")

# Iterate over dictionary
person = {"name": "Alice", "age": 30}

for key in person:
    print(key)

for value in person.values():
    print(value)

for key, value in person.items():
    print(f"{key}: {value}")

# Zip (iterate multiple lists together)
names = ["Alice", "Bob", "Charlie"]
ages = [30, 25, 35]

for name, age in zip(names, ages):
    print(f"{name} is {age} years old")

# Iterate in reverse
for i in reversed(range(5)):
    print(i)  # 4, 3, 2, 1, 0

for fruit in reversed(fruits):
    print(fruit)

# Sorted iteration
numbers = [3, 1, 4, 1, 5, 9]
for num in sorted(numbers):
    print(num)
```

**C# comparison:**
```csharp
// C#
var fruits = new[] { "apple", "banana", "cherry" };
foreach (var fruit in fruits) {
    Console.WriteLine(fruit);
}

for (int i = 0; i < 5; i++) {
    Console.WriteLine(i);
}

// With index
foreach (var (fruit, index) in fruits.Select((f, i) => (f, i))) {
    Console.WriteLine($"{index}: {fruit}");
}

// Dictionary
foreach (var kvp in person) {
    Console.WriteLine($"{kvp.Key}: {kvp.Value}");
}

// Zip
foreach (var (name, age) in names.Zip(ages)) {
    Console.WriteLine($"{name} is {age}");
}
```

## While Loops

```python
# Basic while loop
count = 0
while count < 5:
    print(count)
    count += 1

# While with else (runs if loop completes normally)
count = 0
while count < 5:
    print(count)
    count += 1
else:
    print("Loop completed")

# Infinite loop
while True:
    user_input = input("Enter 'quit' to exit: ")
    if user_input == "quit":
        break
```

**C# comparison:**
```csharp
// C#
int count = 0;
while (count < 5) {
    Console.WriteLine(count);
    count++;
}

while (true) {
    var input = Console.ReadLine();
    if (input == "quit") break;
}
```

## Break, Continue, Pass

```python
# Break - exit loop
for i in range(10):
    if i == 5:
        break  # Exit loop
    print(i)  # Prints 0-4

# Continue - skip to next iteration
for i in range(10):
    if i % 2 == 0:
        continue  # Skip even numbers
    print(i)  # Prints 1, 3, 5, 7, 9

# Pass - do nothing (placeholder)
for i in range(10):
    if i % 2 == 0:
        pass  # TODO: implement later
    else:
        print(i)

# For/else - runs if loop completes without break
for i in range(5):
    if i == 10:
        break
else:
    print("Loop completed normally")  # This runs
```

**C# comparison:**
```csharp
// C#
for (int i = 0; i < 10; i++) {
    if (i == 5) break;
    Console.WriteLine(i);
}

for (int i = 0; i < 10; i++) {
    if (i % 2 == 0) continue;
    Console.WriteLine(i);
}
```

## List Comprehensions

Powerful one-liner syntax for creating lists (no C# equivalent, but similar to LINQ).

```python
# Basic list comprehension
# [expression for item in iterable]
squares = [x**2 for x in range(10)]
# [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# With condition (filter)
# [expression for item in iterable if condition]
evens = [x for x in range(10) if x % 2 == 0]
# [0, 2, 4, 6, 8]

# Transform and filter
squared_evens = [x**2 for x in range(10) if x % 2 == 0]
# [0, 4, 16, 36, 64]

# Multiple for loops (nested)
pairs = [(x, y) for x in range(3) for y in range(3)]
# [(0,0), (0,1), (0,2), (1,0), (1,1), (1,2), (2,0), (2,1), (2,2)]

# With if-else in expression
values = [x if x > 0 else 0 for x in [-2, -1, 0, 1, 2]]
# [0, 0, 0, 1, 2]

# From string
chars = [c for c in "hello"]
# ['h', 'e', 'l', 'l', 'o']

uppercase = [c.upper() for c in "hello"]
# ['H', 'E', 'L', 'L', 'O']

# From list of dicts
users = [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]
names = [user["name"] for user in users]
# ['Alice', 'Bob']

adults = [user for user in users if user["age"] >= 18]
```

**C# comparison (LINQ):**
```csharp
// C#
var squares = Enumerable.Range(0, 10).Select(x => x * x).ToList();

var evens = Enumerable.Range(0, 10).Where(x => x % 2 == 0).ToList();

var squaredEvens = Enumerable.Range(0, 10)
    .Where(x => x % 2 == 0)
    .Select(x => x * x)
    .ToList();

var names = users.Select(u => u.Name).ToList();
var adults = users.Where(u => u.Age >= 18).ToList();
```

## Dictionary Comprehensions

```python
# Dictionary comprehension
# {key_expr: value_expr for item in iterable}
squares = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# From two lists
keys = ["name", "age", "city"]
values = ["Alice", 30, "NYC"]
person = {k: v for k, v in zip(keys, values)}
# {'name': 'Alice', 'age': 30, 'city': 'NYC'}

# With condition
evens = {x: x**2 for x in range(10) if x % 2 == 0}
# {0: 0, 2: 4, 4: 16, 6: 36, 8: 64}

# Transform existing dict
person = {"name": "alice", "age": 30}
upper_keys = {k.upper(): v for k, v in person.items()}
# {'NAME': 'alice', 'AGE': 30}
```

## Set Comprehensions

```python
# Set comprehension
# {expression for item in iterable}
squares = {x**2 for x in range(10)}
# {0, 1, 4, 9, 16, 25, 36, 49, 64, 81}

# Unique characters
unique_chars = {c for c in "hello world"}
# {'h', 'e', 'l', 'o', ' ', 'w', 'r', 'd'}
```

## Generator Expressions

Similar to list comprehensions but lazy (like C# IEnumerable).

```python
# Generator (uses parentheses, not brackets)
squares = (x**2 for x in range(10))  # Generator object

# Lazy evaluation - items generated on demand
for square in squares:
    print(square)

# Convert to list if needed
squares_list = list(squares)

# Use case: memory efficient for large sequences
# This doesn't create a million-item list in memory:
sum_of_squares = sum(x**2 for x in range(1000000))
```

**C# comparison:**
```csharp
// C# (LINQ is lazy by default)
var squares = Enumerable.Range(0, 10).Select(x => x * x);

// Forces evaluation
var squaresList = squares.ToList();
```

## Exercises

Create a file `chapter_04_exercises.py`:

### Exercise 1: FizzBuzz
Write a program that prints numbers 1-100:
- Print "Fizz" for multiples of 3
- Print "Buzz" for multiples of 5
- Print "FizzBuzz" for multiples of both
- Otherwise print the number

### Exercise 2: List Comprehension
- Create a list of squares of numbers 1-10
- Create a list of even numbers from 1-20
- Create a list of lengths of words: ["python", "is", "awesome"]

### Exercise 3: Dictionary Comprehension
- Create a dict mapping numbers 1-5 to their cubes
- From a list of words, create a dict mapping each word to its length
- Given `{"a": 1, "b": 2, "c": 3}`, create a new dict with values doubled

### Exercise 4: Nested Loops
Create a multiplication table (1-10) using nested loops or comprehension.

### Exercise 5: Find Prime Numbers
Write a function that finds all prime numbers up to n using a loop and comprehensions.

### Exercise 6: Pattern Matching (Python 3.10+)
Write a simple calculator using match/case that handles:
- ("add", x, y)
- ("subtract", x, y)
- ("multiply", x, y)
- ("divide", x, y)

## Key Takeaways

1. No parentheses in if statements, no braces
2. Use `elif`, not `else if`
3. Chain comparisons: `0 < x < 10`
4. `for...else` and `while...else` run if loop completes normally
5. List comprehensions are powerful and Pythonic
6. Use `in` for membership testing
7. `range()` is like C# `Enumerable.Range()`
8. `enumerate()` gives you index and value
9. `zip()` combines multiple iterables
10. Generator expressions are lazy (memory efficient)

Next: Chapter 5 - Functions & Lambda
