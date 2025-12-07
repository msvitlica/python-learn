# Chapter 7: Modules & Packages

## What is a Module?

A module is simply a Python file (.py). Any Python file can be imported as a module.

```python
# math_utils.py
def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

PI = 3.14159
```

```python
# main.py
import math_utils

result = math_utils.add(5, 3)
print(math_utils.PI)
```

**C# comparison:**
```csharp
// C# - similar to using namespaces
using MyProject.Utils;

var result = MathUtils.Add(5, 3);
```

## Import Variations

```python
# Import entire module
import math
print(math.sqrt(16))

# Import with alias
import math as m
print(m.sqrt(16))

# Import specific items
from math import sqrt, pi
print(sqrt(16))
print(pi)

# Import all (avoid in production code!)
from math import *
print(sqrt(16))  # No prefix needed

# Import specific items with alias
from math import sqrt as square_root
print(square_root(16))
```

**C# comparison:**
```csharp
// C#
using System.Math;  // Import namespace
using static System.Math;  // Import static members
using M = System.Math;  // Alias

var result = Math.Sqrt(16);
var result2 = M.Sqrt(16);
```

## Creating Your Own Module

```python
# calculator.py
"""
A simple calculator module.
"""

def add(a, b):
    """Add two numbers."""
    return a + b

def subtract(a, b):
    """Subtract b from a."""
    return a - b

def multiply(a, b):
    """Multiply two numbers."""
    return a * b

def divide(a, b):
    """Divide a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

# Module-level variable
VERSION = "1.0.0"

# Code that runs when module is imported
print(f"Calculator module {VERSION} loaded")
```

```python
# main.py
import calculator

result = calculator.add(5, 3)
print(result)

# Or
from calculator import add, subtract
result = add(5, 3)
```

## The `__name__` Variable

```python
# my_module.py
def main():
    print("Running as main program")

if __name__ == "__main__":
    # This only runs when script is executed directly
    # Not when imported as a module
    main()
```

When run directly: `python my_module.py` → executes main()
When imported: `import my_module` → main() doesn't execute

**C# comparison:**
```csharp
// C# - Similar pattern
public class Program {
    static void Main(string[] args) {
        // Entry point
    }
}
```

## Packages

A package is a directory containing an `__init__.py` file.

```
my_package/
    __init__.py
    module1.py
    module2.py
    subpackage/
        __init__.py
        module3.py
```

```python
# my_package/__init__.py
"""My package initialization."""
from .module1 import function1
from .module2 import function2

__version__ = "1.0.0"
__all__ = ["function1", "function2"]  # Defines what * imports
```

```python
# my_package/module1.py
def function1():
    return "Function 1"
```

```python
# my_package/module2.py
def function2():
    return "Function 2"
```

```python
# main.py
import my_package
print(my_package.function1())

# Or
from my_package import function1, function2

# Or
from my_package.subpackage import module3
```

**C# comparison:**
```csharp
// C# - Namespaces and project structure
namespace MyCompany.MyPackage {
    public class Module1 {
        public static string Function1() => "Function 1";
    }
}

// Usage
using MyCompany.MyPackage;
```

## Relative vs Absolute Imports

```python
# Absolute import (from project root)
from my_package.module1 import function1
from my_package.subpackage.module3 import function3

# Relative import (within package)
# In my_package/module2.py:
from .module1 import function1  # Same directory
from ..other_package import something  # Parent directory
from .subpackage.module3 import function3  # Subdirectory
```

**Best practice:** Use absolute imports for clarity, relative for package-internal imports.

## Standard Library Modules

Python has a rich standard library. Common modules:

```python
# os - Operating system interface
import os
print(os.getcwd())  # Current directory
os.mkdir("new_folder")
os.path.join("folder", "file.txt")

# sys - System-specific parameters
import sys
print(sys.version)
print(sys.argv)  # Command line arguments

# datetime - Date and time
from datetime import datetime, timedelta
now = datetime.now()
tomorrow = now + timedelta(days=1)
print(now.strftime("%Y-%m-%d %H:%M:%S"))

# json - JSON encoding/decoding
import json
data = {"name": "Alice", "age": 30}
json_str = json.dumps(data)
data_back = json.loads(json_str)

# random - Random number generation
import random
print(random.randint(1, 10))
print(random.choice(["apple", "banana", "cherry"]))
random.shuffle([1, 2, 3, 4, 5])

# collections - Specialized container types
from collections import defaultdict, Counter, deque
counts = Counter([1, 2, 2, 3, 3, 3])
print(counts)  # {3: 3, 2: 2, 1: 1}

# pathlib - Object-oriented filesystem paths
from pathlib import Path
path = Path("folder/file.txt")
print(path.exists())
print(path.suffix)  # .txt
print(path.stem)    # file

# re - Regular expressions
import re
pattern = r"\d+"
matches = re.findall(pattern, "Age: 30, Year: 2024")
print(matches)  # ['30', '2024']
```

**C# comparison:**
```csharp
// C#
using System.IO;
using System.Text.Json;
using System.Text.RegularExpressions;

// Similar standard library functionality
var cwd = Directory.GetCurrentDirectory();
var now = DateTime.Now;
var json = JsonSerializer.Serialize(data);
```

## Third-Party Packages (pip)

Install packages using pip (Python's package manager).

```bash
# Install a package
pip install requests

# Install specific version
pip install requests==2.28.0

# Install from requirements.txt
pip install -r requirements.txt

# List installed packages
pip list

# Show package info
pip show requests

# Uninstall
pip uninstall requests
```

```python
# Using installed package
import requests

response = requests.get("https://api.github.com")
print(response.status_code)
print(response.json())
```

**C# comparison:**
```csharp
// C# - NuGet package manager
// Install via: dotnet add package Newtonsoft.Json

using Newtonsoft.Json;
```

## Virtual Environments

Isolate project dependencies (like C# project-specific packages).

```bash
# Create virtual environment
python -m venv venv

# Activate (Unix/Mac)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate

# Install packages (in activated environment)
pip install requests

# Deactivate
deactivate

# Create requirements.txt (like packages.config)
pip freeze > requirements.txt

# Install from requirements.txt
pip install -r requirements.txt
```

**C# comparison:**
```csharp
// C# - Each project has its own packages
// Defined in .csproj file or packages.config
```

## Module Search Path

Python searches for modules in this order:
1. Built-in modules
2. Current directory
3. PYTHONPATH environment variable
4. Standard library directories
5. Site-packages (third-party packages)

```python
import sys
print(sys.path)  # Shows module search paths
```

## Useful Third-Party Packages

```python
# requests - HTTP library
import requests
response = requests.get("https://api.example.com")

# pandas - Data analysis
import pandas as pd
df = pd.read_csv("data.csv")

# numpy - Numerical computing
import numpy as np
array = np.array([1, 2, 3, 4, 5])

# pytest - Testing framework
# pytest my_test.py

# flask - Web framework
from flask import Flask
app = Flask(__name__)

# sqlalchemy - SQL toolkit and ORM
from sqlalchemy import create_engine
```

## Exercises

Create a file `chapter_07_exercises.py`:

### Exercise 1: Create a Module
Create a module `string_utils.py` with functions:
- `reverse_string(s)` - reverses a string
- `is_palindrome(s)` - checks if palindrome
- `word_count(s)` - counts words

Import and test it in another file.

### Exercise 2: Package Structure
Create a package `calculator` with submodules:
- `basic.py` - add, subtract, multiply, divide
- `advanced.py` - power, sqrt, factorial

Create `__init__.py` that imports all functions.

### Exercise 3: Standard Library
Use the following standard library modules:
- `datetime`: Print current date and time
- `random`: Generate 10 random numbers
- `json`: Convert a dict to JSON and back
- `pathlib`: Check if a file exists

### Exercise 4: Third-Party Package
Install and use the `requests` library to:
- Make a GET request to `https://api.github.com`
- Print the status code
- Print the JSON response

### Exercise 5: Module Reloading
Create a module, import it, modify it, and reload it using `importlib.reload()`.

## Key Takeaways

1. Any .py file is a module
2. Use `import module` or `from module import item`
3. `if __name__ == "__main__"` for script entry point
4. Packages are directories with `__init__.py`
5. Use absolute imports for clarity
6. `pip` is the package manager (like NuGet)
7. Virtual environments isolate project dependencies
8. Standard library is extensive - learn it!
9. Common third-party packages: requests, pandas, numpy
10. Module search path: current dir → PYTHONPATH → stdlib → site-packages

Next: Chapter 8 - Exception Handling
