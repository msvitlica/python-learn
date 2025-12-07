# Chapter 8: Exception Handling

## Basic Try/Except

```python
# Basic exception handling
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")

# Multiple except blocks
try:
    value = int("abc")
except ValueError:
    print("Invalid integer")
except TypeError:
    print("Type error occurred")

# Catch multiple exception types
try:
    # Some code
    pass
except (ValueError, TypeError):
    print("ValueError or TypeError occurred")

# Generic exception (catch all)
try:
    # Some code
    pass
except Exception as e:
    print(f"An error occurred: {e}")
```

**C# comparison:**
```csharp
// C#
try {
    var result = 10 / 0;
} catch (DivideByZeroException) {
    Console.WriteLine("Cannot divide by zero!");
}

try {
    var value = int.Parse("abc");
} catch (FormatException) {
    Console.WriteLine("Invalid integer");
} catch (Exception ex) {
    Console.WriteLine($"An error occurred: {ex.Message}");
}
```

## Try/Except/Else/Finally

```python
# Else clause - runs if no exception occurred
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Error!")
else:
    print("Success! Result:", result)

# Finally clause - always runs
try:
    file = open("data.txt", "r")
    data = file.read()
except FileNotFoundError:
    print("File not found")
finally:
    file.close()  # Always closes file

# All together
try:
    value = int(input("Enter a number: "))
    result = 100 / value
except ValueError:
    print("Invalid input")
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print(f"Result: {result}")
finally:
    print("Cleanup done")
```

**C# comparison:**
```csharp
// C#
try {
    var result = 10 / 2;
    // No direct 'else' equivalent
    Console.WriteLine($"Success! Result: {result}");
} catch (DivideByZeroException) {
    Console.WriteLine("Error!");
} finally {
    Console.WriteLine("Cleanup done");
}
```

## Raising Exceptions

```python
# Raise an exception
def divide(a, b):
    if b == 0:
        raise ValueError("Denominator cannot be zero")
    return a / b

# Raise with no arguments (re-raises current exception)
try:
    divide(10, 0)
except ValueError:
    print("Caught error, re-raising...")
    raise  # Re-raises the same exception

# Raise different exception
try:
    value = int("abc")
except ValueError:
    raise TypeError("Invalid type") from None  # Hide original exception

# Chaining exceptions
try:
    value = int("abc")
except ValueError as e:
    raise TypeError("Invalid type") from e  # Chain exceptions
```

**C# comparison:**
```csharp
// C#
public int Divide(int a, int b) {
    if (b == 0)
        throw new ArgumentException("Denominator cannot be zero");
    return a / b;
}

try {
    Divide(10, 0);
} catch (ArgumentException) {
    Console.WriteLine("Caught error, re-throwing...");
    throw;  // Re-throws
}

// Inner exception
try {
    int.Parse("abc");
} catch (FormatException ex) {
    throw new InvalidOperationException("Invalid type", ex);
}
```

## Common Built-in Exceptions

```python
# ValueError - Invalid value
int("abc")  # ValueError

# TypeError - Wrong type
"hello" + 5  # TypeError

# IndexError - Index out of range
list_items = [1, 2, 3]
list_items[10]  # IndexError

# KeyError - Key not in dictionary
d = {"a": 1}
d["b"]  # KeyError

# FileNotFoundError - File doesn't exist
open("nonexistent.txt")  # FileNotFoundError

# AttributeError - Attribute doesn't exist
obj = object()
obj.nonexistent  # AttributeError

# ZeroDivisionError - Division by zero
10 / 0  # ZeroDivisionError

# ImportError - Module not found
import nonexistent_module  # ImportError

# NameError - Variable not defined
print(undefined_variable)  # NameError

# RuntimeError - Generic runtime error
```

## Custom Exceptions

```python
# Define custom exception
class ValidationError(Exception):
    """Raised when validation fails."""
    pass

class NegativeValueError(ValidationError):
    """Raised when value is negative."""
    def __init__(self, value):
        self.value = value
        super().__init__(f"Negative value not allowed: {value}")

# Use custom exception
def validate_age(age):
    if age < 0:
        raise NegativeValueError(age)
    if age > 150:
        raise ValidationError("Age too high")
    return True

try:
    validate_age(-5)
except NegativeValueError as e:
    print(f"Error: {e}")
    print(f"Invalid value was: {e.value}")
except ValidationError as e:
    print(f"Validation error: {e}")
```

**C# comparison:**
```csharp
// C#
public class ValidationException : Exception {
    public ValidationException(string message) : base(message) { }
}

public class NegativeValueException : ValidationException {
    public int Value { get; }

    public NegativeValueException(int value)
        : base($"Negative value not allowed: {value}") {
        Value = value;
    }
}
```

## Exception Hierarchy

```python
# Exception hierarchy
try:
    # Some code
    pass
except ValueError:
    # Catches ValueError
    pass
except Exception:
    # Catches all other exceptions (except SystemExit, KeyboardInterrupt)
    pass

# IMPORTANT: Order matters! More specific exceptions first
try:
    pass
except Exception:  # Catches everything
    pass
except ValueError:  # Never reached!
    pass
```

Common hierarchy:
```
BaseException
├── Exception
│   ├── ValueError
│   ├── TypeError
│   ├── KeyError
│   ├── IndexError
│   ├── AttributeError
│   ├── FileNotFoundError
│   └── ...
├── KeyboardInterrupt
└── SystemExit
```

## Context Managers (Better Resource Management)

```python
# Problem: File might not close if exception occurs
file = open("data.txt", "r")
try:
    data = file.read()
finally:
    file.close()

# Better: Use with statement (context manager)
with open("data.txt", "r") as file:
    data = file.read()
    # File automatically closes, even if exception occurs

# Multiple context managers
with open("input.txt", "r") as infile, open("output.txt", "w") as outfile:
    data = infile.read()
    outfile.write(data.upper())
```

**C# comparison:**
```csharp
// C# using statement
using (var file = File.OpenText("data.txt")) {
    var data = file.ReadToEnd();
    // File automatically disposed
}

// C# 8+ using declaration
using var file = File.OpenText("data.txt");
var data = file.ReadToEnd();
```

## Creating Custom Context Managers

```python
# Using class
class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file:
            self.file.close()
        # Return False to propagate exception, True to suppress
        return False

# Usage
with FileManager("data.txt", "r") as file:
    data = file.read()

# Using contextlib (simpler)
from contextlib import contextmanager

@contextmanager
def file_manager(filename, mode):
    file = open(filename, mode)
    try:
        yield file
    finally:
        file.close()

# Usage
with file_manager("data.txt", "r") as file:
    data = file.read()
```

## Assertions

```python
# Assert statement - for debugging
def calculate_average(numbers):
    assert len(numbers) > 0, "List cannot be empty"
    return sum(numbers) / len(numbers)

# Raises AssertionError if condition is False
calculate_average([])  # AssertionError: List cannot be empty

# Assertions can be disabled with -O flag
# python -O script.py

# Better for production: Use exceptions
def calculate_average(numbers):
    if len(numbers) == 0:
        raise ValueError("List cannot be empty")
    return sum(numbers) / len(numbers)
```

**C# comparison:**
```csharp
// C#
using System.Diagnostics;

public double CalculateAverage(List<int> numbers) {
    Debug.Assert(numbers.Count > 0, "List cannot be empty");
    return numbers.Average();
}

// Or throw exception
if (numbers.Count == 0)
    throw new ArgumentException("List cannot be empty");
```

## Best Practices

```python
# 1. Be specific with exceptions
try:
    value = int("abc")
except ValueError:  # Good - specific
    pass

# Not:
except Exception:  # Bad - too broad
    pass

# 2. Don't use bare except
try:
    pass
except:  # Bad - catches KeyboardInterrupt, SystemExit, etc.
    pass

# 3. Clean up resources
with open("file.txt") as f:  # Good - auto cleanup
    pass

# Not:
f = open("file.txt")
# ... might not close

# 4. Don't use exceptions for flow control
# Bad:
try:
    value = my_dict[key]
except KeyError:
    value = default

# Good:
value = my_dict.get(key, default)

# 5. Provide meaningful error messages
raise ValueError("Age must be between 0 and 150")  # Good
raise ValueError()  # Bad

# 6. Log exceptions properly
import logging

try:
    risky_operation()
except Exception as e:
    logging.error(f"Operation failed: {e}", exc_info=True)
    raise
```

## Exercises

Create a file `chapter_08_exercises.py`:

### Exercise 1: Basic Exception Handling
Write a function that:
- Takes a list and an index
- Returns the element at that index
- Handles IndexError gracefully

### Exercise 2: Multiple Exceptions
Write a function that:
- Takes two strings (numbers)
- Converts them to integers and divides
- Handles ValueError and ZeroDivisionError

### Exercise 3: Custom Exception
Create a custom `InvalidEmailError` exception.
Write a function that validates an email (must contain @).
Raise the exception if invalid.

### Exercise 4: Try/Except/Else/Finally
Write a function that:
- Opens a file
- Reads its contents
- Uses else clause to print success
- Uses finally to ensure file closes

### Exercise 5: Context Manager
Create a context manager (using class) for a simple timer that:
- Prints "Timer started" on entry
- Prints "Timer stopped" and elapsed time on exit

### Exercise 6: Exception Chaining
Write code that catches one exception and raises another with chaining.

## Key Takeaways

1. Use `try/except` for exception handling
2. `else` clause runs if no exception occurred
3. `finally` always runs (cleanup code)
4. Be specific with exception types
5. Use `raise` to throw exceptions
6. Custom exceptions inherit from `Exception`
7. Order exception handlers from specific to general
8. Use `with` statement for resource management
9. Don't use bare `except:` (catches too much)
10. Don't use exceptions for normal flow control

Next: Chapter 9 - File I/O & Context Managers
