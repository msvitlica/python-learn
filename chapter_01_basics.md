# Chapter 1: Python Basics & Syntax Differences

## Philosophy: The Zen of Python

Python has a strong philosophy. Type this in a Python REPL:

```python
import this
```

Key takeaways: **Explicit is better than implicit**, **Readability counts**, **There should be one obvious way to do it**.

## Key Syntax Differences from C#

### 1. No Semicolons or Braces

**C#:**
```csharp
if (x > 5) {
    Console.WriteLine("Greater");
}
```

**Python:**
```python
if x > 5:
    print("Greater")
```

Python uses **indentation** (4 spaces) instead of braces. This is enforced by the language.

### 2. No Variable Type Declarations

**C#:**
```csharp
string name = "John";
int age = 30;
```

**Python:**
```python
name = "John"
age = 30
```

Python is dynamically typed. The type is determined at runtime.

### 3. Comments

**C#:**
```csharp
// Single line
/* Multi
   line */
```

**Python:**
```python
# Single line
"""
Multi-line strings serve as
multi-line comments
"""
```

### 4. String Formatting

**C# (interpolation):**
```csharp
var name = "Alice";
var message = $"Hello, {name}!";
```

**Python (f-strings, Python 3.6+):**
```python
name = "Alice"
message = f"Hello, {name}!"
```

### 5. Boolean Values

**C#:** `true`, `false`
**Python:** `True`, `False` (capitalized!)

**C#:** `null`
**Python:** `None`

### 6. String Quotes

Python treats single and double quotes identically:

```python
name1 = 'Alice'
name2 = "Bob"
multi = """This is a
multi-line string"""
```

### 7. Printing to Console

**C#:**
```csharp
Console.WriteLine("Hello");
Console.Write("No newline");
```

**Python:**
```python
print("Hello")
print("No newline", end="")
```

### 8. Naming Conventions

| Type | C# | Python |
|------|-----|--------|
| Variables | camelCase | snake_case |
| Functions | PascalCase | snake_case |
| Classes | PascalCase | PascalCase |
| Constants | UPPER_CASE | UPPER_CASE |
| Private | _privateField | _private_method |

**C#:**
```csharp
public class UserAccount {
    private string _userName;

    public void GetUserData() { }
}
```

**Python:**
```python
class UserAccount:
    def __init__(self):
        self._user_name = None

    def get_user_data(self):
        pass
```

## JavaScript Similarities

If you know JavaScript, you'll find these familiar:

```python
# Lists are like JS arrays
numbers = [1, 2, 3, 4]

# Dictionaries are like JS objects
person = {
    "name": "Alice",
    "age": 30
}

# Dynamic typing
x = 5
x = "now a string"  # This is fine (but usually bad practice)
```

## The Interactive REPL

Unlike C#, Python has an excellent REPL (Read-Eval-Print Loop):

```bash
python
>>> 2 + 2
4
>>> name = "Alice"
>>> f"Hello, {name}"
'Hello, Alice'
```

Use it to experiment!

## Exercises

Create a file `chapter_01_exercises.py` and complete these exercises:

### Exercise 1: Hello, Python
Print "Hello, Python!" to the console.

### Exercise 2: Variables
Create variables for your name, age, and whether you like Python (boolean). Print them using an f-string.

### Exercise 3: Simple Math
Calculate and print:
- 15 + 27
- 100 - 37
- 12 * 8
- 100 / 3 (notice it returns a float!)
- 100 // 3 (integer division)
- 100 % 3 (modulo)
- 2 ** 10 (exponentiation)

### Exercise 4: String Practice
Create a multi-line string that contains a short poem or message. Print it.

### Exercise 5: Type Checking
Use the `type()` function to check the types of:
- An integer
- A string
- A boolean
- None

Example: `print(type(42))`

## Key Takeaways

1. Indentation matters in Python (4 spaces is standard)
2. No semicolons, no braces for code blocks
3. Use snake_case for variables and functions
4. `None`, `True`, `False` are capitalized
5. F-strings are your friend for string formatting
6. The REPL is great for experimentation

Next: Chapter 2 - Variables, Types & None
