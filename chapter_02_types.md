# Chapter 2: Variables, Types & Type Hints

## Dynamic vs Static Typing

**C#** is statically typed - types are checked at compile time.
**Python** is dynamically typed - types are checked at runtime.

```python
# Python infers types at runtime
x = 5          # int
x = "hello"    # now a string (legal but usually bad practice)
```

## Basic Types

### Numeric Types

```python
# Integer (arbitrary precision - no int32/int64 distinction!)
age = 30
big_number = 999999999999999999999999999  # No overflow!

# Float (always 64-bit, like C# double)
price = 19.99
scientific = 1.5e-10

# Complex (no C# equivalent)
complex_num = 3 + 4j
```

**C# vs Python:**
```csharp
// C#
int x = 5;
long bigNum = 5000000000L;
double y = 3.14;
decimal precise = 99.99m;  // For financial calculations
```

```python
# Python
x = 5          # int (arbitrary precision)
big_num = 5000000000  # Still just int!
y = 3.14       # float (64-bit)
# For precise decimals, use Decimal from decimal module
from decimal import Decimal
precise = Decimal('99.99')
```

### Strings

```python
# Single or double quotes (identical)
name1 = 'Alice'
name2 = "Bob"

# Triple quotes for multi-line
message = """This is a
multi-line
string"""

# Raw strings (ignore escape sequences)
path = r"C:\Users\name\file.txt"  # Familiar for C# developers!

# F-strings (Python 3.6+) - like C# interpolation
name = "Alice"
age = 30
message = f"{name} is {age} years old"
message_expr = f"{name} is {age + 5} in 5 years"

# String operations
text = "hello"
print(text.upper())      # HELLO
print(text.capitalize()) # Hello
print(text * 3)          # hellohellohello (no C# equivalent!)
print("ll" in text)      # True (substring check)
```

**C# comparison:**
```csharp
// C#
var name = "Alice";
var message = $"{name} is {age} years old";  // Interpolation
var verbatim = @"C:\Users\name\file.txt";   // Verbatim string
var multiLine = @"This is a
multi-line
string";
```

### Booleans

```python
is_active = True   # Note: Capital T
is_valid = False   # Note: Capital F

# Truthy and Falsy values (like JavaScript!)
# Falsy: False, None, 0, 0.0, "", [], {}, ()
# Everything else is Truthy

if "hello":  # Non-empty string is truthy
    print("This runs")

if []:  # Empty list is falsy
    print("This won't run")

# Boolean operations
result = True and False  # False
result = True or False   # True
result = not True        # False
```

**C# has explicit boolean checking:**
```csharp
// C#
string text = "hello";
if (!string.IsNullOrEmpty(text)) { }  // Explicit check

// Python
text = "hello"
if text:  # Implicit truthy check
    pass
```

### None Type

```python
# None is Python's null
value = None

# Check for None (use 'is', not '==')
if value is None:
    print("Value is None")

if value is not None:
    print("Value has a value")
```

**C# comparison:**
```csharp
// C#
string? value = null;
if (value == null) { }
if (value != null) { }

// Or with C# 8+
if (value is null) { }
if (value is not null) { }
```

## Type Hints (Python 3.5+)

Python supports optional type hints similar to TypeScript!

```python
# Basic type hints
def greet(name: str) -> str:
    return f"Hello, {name}"

age: int = 30
price: float = 19.99
is_active: bool = True
data: str = "hello"

# Optional types (from typing module)
from typing import Optional, List, Dict, Tuple, Union

def find_user(user_id: int) -> Optional[str]:
    # Returns str or None
    if user_id == 1:
        return "Alice"
    return None

# Collection types
names: List[str] = ["Alice", "Bob"]
ages: Dict[str, int] = {"Alice": 30, "Bob": 25}
coords: Tuple[float, float] = (10.5, 20.3)

# Union types
def process(value: Union[int, str]) -> str:
    return str(value)

# Any type (opt-out of type checking)
from typing import Any
data: Any = "can be anything"
```

**Modern Python 3.10+ syntax:**
```python
# Python 3.10+ allows simpler union syntax
def process(value: int | str) -> str:
    return str(value)

# Built-in generics (Python 3.9+)
names: list[str] = ["Alice", "Bob"]
ages: dict[str, int] = {"Alice": 30}
```

**C# comparison:**
```csharp
// C#
public string Greet(string name) => $"Hello, {name}";

int age = 30;
double price = 19.99;
bool isActive = true;

// Nullable types
public string? FindUser(int userId) {
    if (userId == 1) return "Alice";
    return null;
}

List<string> names = new List<string> { "Alice", "Bob" };
Dictionary<string, int> ages = new() { {"Alice", 30} };
```

## Type Checking and Conversion

```python
# Check type
x = 5
print(type(x))        # <class 'int'>
print(isinstance(x, int))  # True

# Type conversion
x = "123"
num = int(x)          # Convert string to int
text = str(456)       # Convert int to string
f = float("3.14")     # Convert string to float

# Checking multiple types
value = 5
if isinstance(value, (int, float)):
    print("It's a number")
```

**C# comparison:**
```csharp
// C#
var x = 5;
Console.WriteLine(x.GetType());  // System.Int32

// Type checking
if (x is int) { }

// Conversion
var num = int.Parse("123");
var text = 456.ToString();
var f = double.Parse("3.14");
```

## Constants

```python
# Python has no const keyword!
# Convention: Use UPPER_CASE for constants
MAX_CONNECTIONS = 100
API_KEY = "abc123"

# These can still be reassigned (it's just a convention)
# For true constants, you'd use a frozen dataclass or enum
```

**C# comparison:**
```csharp
// C#
const int MAX_CONNECTIONS = 100;
const string API_KEY = "abc123";
readonly int configValue = 50;  // Set once, in constructor
```

## Variable Scope

```python
# Global scope
global_var = "I'm global"

def my_function():
    # Local scope
    local_var = "I'm local"
    print(global_var)  # Can read global

    # To modify global, need 'global' keyword
    global global_var
    global_var = "Modified"

# No block scope (unlike C# and JS)
if True:
    x = 5

print(x)  # x is accessible here! (Unlike C#)

# Loop variables also leak
for i in range(3):
    pass
print(i)  # i is still accessible (i = 2)
```

**C# has block scope:**
```csharp
// C#
if (true) {
    int x = 5;
}
// x is NOT accessible here
```

## Exercises

Create a file `chapter_02_exercises.py`:

### Exercise 1: Type Exploration
Create variables of each basic type (int, float, str, bool, None) and print their types using `type()`.

### Exercise 2: Type Conversion
- Create a string "42" and convert it to an integer
- Create an integer 100 and convert it to a string
- Create a float 3.14159 and convert it to an integer (note what happens!)
- Try converting "hello" to an integer - what happens?

### Exercise 3: String Manipulation
Create a variable with your full name and:
- Print it in uppercase
- Print it in lowercase
- Print the length using `len()`
- Check if "a" is in your name
- Replace a letter with another letter

### Exercise 4: Type Hints
Write a function with type hints that:
- Takes two integers as parameters
- Returns their sum as an integer
- Test it with different inputs

### Exercise 5: Truthy/Falsy
Test these values in an if statement and predict which are truthy:
- `""` (empty string)
- `"hello"`
- `0`
- `1`
- `[]` (empty list)
- `[1, 2, 3]`
- `None`

### Exercise 6: None Handling
Write a function that takes an optional parameter (can be None) and:
- Returns "No value" if the parameter is None
- Returns the value converted to uppercase if it's a string
- Use type hints including Optional

## Key Takeaways

1. Python is dynamically typed but supports optional type hints
2. Use UPPER_CASE for constants (convention only)
3. Integers have arbitrary precision (no overflow!)
4. Use `is` for None checking, not `==`
5. Empty containers, 0, and None are falsy
6. Variables have function scope, not block scope
7. F-strings are the modern way to format strings

Next: Chapter 3 - Collections (Lists, Tuples, Sets, Dictionaries)
