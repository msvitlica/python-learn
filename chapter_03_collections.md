# Chapter 3: Collections

Python has four main built-in collection types. Coming from C#, think of them this way:
- **List** → `List<T>` (but dynamic)
- **Tuple** → immutable list (no C# equivalent, closest: readonly array)
- **Set** → `HashSet<T>`
- **Dictionary** → `Dictionary<TKey, TValue>`

## Lists (Mutable, Ordered)

Lists are like C# `List<T>` but can hold mixed types.

```python
# Creating lists
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]  # Different types!
empty = []
also_empty = list()

# Access by index (0-based, like C#)
first = numbers[0]     # 1
last = numbers[-1]     # 5 (negative indexing!)
second_last = numbers[-2]  # 4

# Slicing (no C# equivalent)
subset = numbers[1:4]   # [2, 3, 4] - from index 1 to 3
first_three = numbers[:3]   # [1, 2, 3]
last_two = numbers[-2:]     # [4, 5]
every_second = numbers[::2] # [1, 3, 5]
reversed_list = numbers[::-1]  # [5, 4, 3, 2, 1]

# Adding elements
numbers.append(6)           # Add to end
numbers.insert(0, 0)        # Insert at index
numbers.extend([7, 8])      # Add multiple
combined = numbers + [9, 10]  # Concatenation

# Removing elements
numbers.remove(5)           # Remove first occurrence of value
popped = numbers.pop()      # Remove and return last element
popped_at = numbers.pop(0)  # Remove at index
numbers.clear()             # Remove all

# Other operations
numbers = [1, 2, 3, 4, 5]
length = len(numbers)       # 5
count = numbers.count(3)    # 1 (occurrences)
index = numbers.index(3)    # 2 (first index of value)
numbers.reverse()           # Reverse in-place
numbers.sort()              # Sort in-place
sorted_copy = sorted(numbers)  # Return sorted copy

# Checking membership
if 3 in numbers:
    print("Found!")

if 10 not in numbers:
    print("Not found!")
```

**C# comparison:**
```csharp
// C#
var numbers = new List<int> { 1, 2, 3, 4, 5 };
var first = numbers[0];
var last = numbers[^1];  // C# 8+ index from end

numbers.Add(6);
numbers.Insert(0, 0);
numbers.AddRange(new[] { 7, 8 });

numbers.Remove(5);
numbers.RemoveAt(0);
numbers.Clear();

var length = numbers.Count;
numbers.Reverse();
numbers.Sort();

if (numbers.Contains(3)) { }
```

## Tuples (Immutable, Ordered)

Tuples are immutable sequences. Use them for fixed collections.

```python
# Creating tuples
point = (10, 20)
person = ("Alice", 30, "Engineer")
single = (1,)  # Note the comma!
empty = ()

# Access by index
x = point[0]  # 10
y = point[1]  # 20

# Unpacking (destructuring)
x, y = point
name, age, job = person

# Swapping (Pythonic!)
a, b = 1, 2
a, b = b, a  # Swap without temp variable

# Tuples are immutable
# point[0] = 15  # TypeError!

# But can be used as dict keys (lists cannot!)
locations = {
    (0, 0): "Origin",
    (10, 20): "Point A"
}
```

**C# comparison:**
```csharp
// C# (Tuples added in C# 7)
var point = (10, 20);
var person = (Name: "Alice", Age: 30, Job: "Engineer");

var (x, y) = point;  // Deconstruction
var (name, age, job) = person;

// C# tuples are also immutable value types
```

## Sets (Mutable, Unordered, Unique)

Sets store unique values only. Like C# `HashSet<T>`.

```python
# Creating sets
numbers = {1, 2, 3, 4, 5}
unique = {1, 2, 2, 3, 3}  # {1, 2, 3} - duplicates removed
empty = set()  # Note: {} creates empty dict, not set!

# Adding elements
numbers.add(6)
numbers.update([7, 8, 9])  # Add multiple

# Removing elements
numbers.remove(5)     # KeyError if not found
numbers.discard(5)    # No error if not found
popped = numbers.pop()  # Remove arbitrary element

# Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

union = a | b           # {1, 2, 3, 4, 5, 6}
intersection = a & b    # {3, 4}
difference = a - b      # {1, 2}
symmetric_diff = a ^ b  # {1, 2, 5, 6}

# Or using methods
union = a.union(b)
intersection = a.intersection(b)
difference = a.difference(b)

# Membership testing (very fast - O(1))
if 3 in a:
    print("Found!")

# Subset/Superset
is_subset = {1, 2} <= {1, 2, 3}  # True
is_superset = {1, 2, 3} >= {1, 2}  # True
```

**C# comparison:**
```csharp
// C#
var numbers = new HashSet<int> { 1, 2, 3, 4, 5 };

numbers.Add(6);
numbers.UnionWith(new[] { 7, 8, 9 });

numbers.Remove(5);

var a = new HashSet<int> { 1, 2, 3, 4 };
var b = new HashSet<int> { 3, 4, 5, 6 };

a.UnionWith(b);
a.IntersectWith(b);
a.ExceptWith(b);

if (numbers.Contains(3)) { }
```

## Dictionaries (Mutable, Unordered, Key-Value)

Dictionaries are like C# `Dictionary<TKey, TValue>`. Keys must be immutable.

```python
# Creating dictionaries
person = {
    "name": "Alice",
    "age": 30,
    "job": "Engineer"
}

empty = {}
also_empty = dict()

# Access values
name = person["name"]  # KeyError if key doesn't exist!
age = person.get("age")  # Returns None if key doesn't exist
age = person.get("age", 0)  # Default value

# Adding/Updating
person["city"] = "NYC"  # Add new key
person["age"] = 31      # Update existing

# Removing
del person["job"]
popped = person.pop("city")  # Remove and return value
person.clear()

# Checking keys
person = {"name": "Alice", "age": 30}

if "name" in person:
    print("Key exists")

# Iterating
for key in person:
    print(key, person[key])

for key, value in person.items():
    print(f"{key}: {value}")

for key in person.keys():
    print(key)

for value in person.values():
    print(value)

# Dictionary comprehension
squares = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# Merging dictionaries (Python 3.9+)
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged = dict1 | dict2

# Update method
dict1.update(dict2)  # Merges dict2 into dict1
```

**C# comparison:**
```csharp
// C#
var person = new Dictionary<string, object> {
    {"name", "Alice"},
    {"age", 30},
    {"job", "Engineer"}
};

var name = person["name"];
person.TryGetValue("age", out var age);

person["city"] = "NYC";
person.Remove("job");

if (person.ContainsKey("name")) { }

foreach (var kvp in person) {
    Console.WriteLine($"{kvp.Key}: {kvp.Value}");
}

foreach (var key in person.Keys) { }
foreach (var value in person.Values) { }
```

## Nested Collections

```python
# List of lists (2D array)
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print(matrix[0][1])  # 2

# List of dictionaries
users = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25}
]

# Dictionary of lists
groups = {
    "admins": ["Alice", "Bob"],
    "users": ["Charlie", "David"]
}
```

## Collection Type Hints

```python
from typing import List, Dict, Set, Tuple

# Type hints for collections
names: List[str] = ["Alice", "Bob"]
ages: Dict[str, int] = {"Alice": 30}
numbers: Set[int] = {1, 2, 3}
point: Tuple[int, int] = (10, 20)

# Nested
matrix: List[List[int]] = [[1, 2], [3, 4]]
users: List[Dict[str, str]] = [{"name": "Alice"}]

# Python 3.9+ simpler syntax
names: list[str] = ["Alice", "Bob"]
ages: dict[str, int] = {"Alice": 30}
```

## Common Patterns

```python
# Remove duplicates from list
numbers = [1, 2, 2, 3, 3, 4]
unique = list(set(numbers))

# Count occurrences
from collections import Counter
numbers = [1, 2, 2, 3, 3, 3]
counts = Counter(numbers)  # {3: 3, 2: 2, 1: 1}

# Default dict (avoid KeyError)
from collections import defaultdict
counts = defaultdict(int)  # Default value is 0
counts["a"] += 1  # No KeyError!

# Sort dictionary by value
person = {"name": "Alice", "age": 30, "score": 95}
sorted_items = sorted(person.items(), key=lambda x: x[1])
```

## Exercises

Create a file `chapter_03_exercises.py`:

### Exercise 1: List Operations
Create a list of numbers 1-10, then:
- Get the first 3 elements
- Get the last 3 elements
- Get every other element
- Reverse the list
- Add 11 to the end
- Remove the number 5

### Exercise 2: Tuple Unpacking
Create a tuple with (name, age, city). Unpack it into three variables and print them.

### Exercise 3: Set Operations
Create two sets:
- Set A: {1, 2, 3, 4, 5}
- Set B: {4, 5, 6, 7, 8}

Find and print:
- Union
- Intersection
- Elements in A but not in B
- Elements in B but not in A

### Exercise 4: Dictionary Practice
Create a dictionary representing a product with keys: name, price, quantity.
- Add a new key "category"
- Update the price
- Print all keys and values
- Check if "discount" key exists

### Exercise 5: List of Dictionaries
Create a list of 3 dictionaries, each representing a person (name, age).
- Iterate and print each person's information
- Find and print the oldest person
- Calculate the average age

### Exercise 6: Remove Duplicates
Given a list: `[1, 2, 2, 3, 3, 3, 4, 4, 4, 4]`
- Remove duplicates and print the unique list
- Keep the original order (hint: dict preserves insertion order in Python 3.7+)

## Key Takeaways

1. Lists are mutable and ordered - use them most often
2. Tuples are immutable - use for fixed data and as dict keys
3. Sets store unique values - great for membership testing and removing duplicates
4. Dictionaries are key-value pairs - keys must be immutable
5. Negative indexing: `-1` is the last element
6. Slicing syntax: `[start:end:step]`
7. Use `in` for membership testing (works on all collections)
8. Python 3.7+ dictionaries maintain insertion order

Next: Chapter 4 - Control Flow & Comprehensions
