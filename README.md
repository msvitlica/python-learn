# Python for C# Developers

A comprehensive, hands-on guide to learning Python for developers with C# (and JavaScript) experience. This course focuses on practical syntax differences and includes exercises for each topic.

## About This Course

This course is designed specifically for experienced developers transitioning to Python. Instead of teaching programming fundamentals, it focuses on:

- **Syntax differences** between C# and Python
- **Pythonic patterns** and idioms
- **Practical exercises** to build muscle memory
- **Real-world examples** you can relate to

## Prerequisites

- 10+ years of C# experience (or similar OOP language)
- Basic understanding of programming concepts
- Python 3.8+ installed on your system

## Course Structure

### Chapter 1: Python Basics & Syntax Differences
[📖 Read Chapter](chapter_01_basics.md) | [💻 Exercises](chapter_01_exercises.py)

- No semicolons or braces (indentation-based)
- Dynamic typing
- String formatting (f-strings)
- Boolean values and None
- Naming conventions
- The REPL

**Key C# differences:** No braces, `None` instead of `null`, `True/False` capitalized

---

### Chapter 2: Variables, Types & Type Hints
[📖 Read Chapter](chapter_02_types.md) | [💻 Exercises](chapter_02_exercises.py)

- Dynamic vs static typing
- Basic types (int, float, str, bool)
- Type hints (optional)
- Type conversion
- Truthy/Falsy values
- Variable scope

**Key C# differences:** Optional type hints, arbitrary precision integers, implicit truthy/falsy

---

### Chapter 3: Collections
[📖 Read Chapter](chapter_03_collections.md) | [💻 Exercises](chapter_03_exercises.py)

- Lists (mutable, ordered) → `List<T>`
- Tuples (immutable, ordered) → no direct equivalent
- Sets (unique values) → `HashSet<T>`
- Dictionaries (key-value) → `Dictionary<TKey, TValue>`
- Slicing and indexing
- Collection operations

**Key C# differences:** Negative indexing, slicing syntax, tuples are immutable

---

### Chapter 4: Control Flow & Comprehensions
[📖 Read Chapter](chapter_04_control_flow.md) | [💻 Exercises](chapter_04_exercises.py)

- If/elif/else statements
- Match statement (Python 3.10+) → `switch`
- For loops and while loops
- Break, continue, pass
- List/dict/set comprehensions → LINQ
- Generator expressions

**Key C# differences:** `elif` not `else if`, no parentheses in if, comprehensions vs LINQ

---

### Chapter 5: Functions & Lambda
[📖 Read Chapter](chapter_05_functions.md) | [💻 Exercises](chapter_05_exercises.py)

- Function definition and syntax
- Type hints for functions
- Default parameters
- Variable arguments (`*args`, `**kwargs`)
- Lambda functions
- Higher-order functions
- Closures and scope

**Key C# differences:** `*args/**kwargs` vs `params`, explicit `self`, multiple return values

---

### Chapter 6: Classes & OOP
[📖 Read Chapter](chapter_06_classes.md) | [💻 Exercises](chapter_06_exercises.py)

- Basic class syntax
- `__init__` constructor
- Properties with `@property`
- Class methods and static methods
- Inheritance and multiple inheritance
- Abstract classes
- Special methods (magic/dunder methods)
- Dataclasses

**Key C# differences:** No access modifiers, explicit `self`, multiple inheritance, dunder methods

---

### Chapter 7: Modules & Packages
[📖 Read Chapter](chapter_07_modules.md) | [💻 Exercises](chapter_07_exercises.py)

- Modules and imports
- Creating packages
- `__init__.py` and `__name__`
- Standard library overview
- Third-party packages (pip)
- Virtual environments

**Key C# differences:** `pip` vs NuGet, virtual environments, `__init__.py`

---

### Chapter 8: Exception Handling
[📖 Read Chapter](chapter_08_exceptions.md) | [💻 Exercises](chapter_08_exceptions.py)

- Try/except/else/finally
- Raising exceptions
- Custom exceptions
- Exception hierarchy
- Context managers (with statement)
- Best practices (EAFP)

**Key C# differences:** `except` not `catch`, `else` clause, EAFP pattern

---

### Chapter 9: File I/O & Working with Files
[📖 Read Chapter](chapter_09_file_io.md) | [💻 Exercises](chapter_09_exercises.py)

- Reading and writing files
- File modes
- Working with paths (pathlib)
- CSV and JSON files
- Temporary files
- File compression

**Key C# differences:** `pathlib` vs `System.IO.Path`, `with` statement

---

### Chapter 10: Pythonic Patterns & Best Practices
[📖 Read Chapter](chapter_10_pythonic.md) | [💻 Exercises](chapter_10_exercises.py)

- The Zen of Python
- Pythonic vs non-Pythonic code
- EAFP vs LBYL
- Unpacking and destructuring
- Built-in functions (enumerate, zip, any, all)
- Decorators (basics)
- Code style (PEP 8)

**Key C# differences:** Python idioms, comprehensions over loops, EAFP philosophy

---

## How to Use This Course

### 1. Read Each Chapter
Start with Chapter 1 and work sequentially. Each chapter builds on previous concepts.

### 2. Complete the Exercises
After reading each chapter, complete the corresponding exercises file. Don't skip this step - it builds muscle memory!

### 3. Run the Code
Try the examples in the Python REPL or create small test files:
```bash
python
>>> # Try examples here
```

### 4. Practice Daily
Spend 30-60 minutes daily. Consistency is more important than long sessions.

### 5. Build Something
After completing the course, build a small project to apply what you've learned.

## Setup Instructions

### 1. Install Python
```bash
# Check if Python is installed
python --version  # or python3 --version

# Should be Python 3.8 or higher
```

Download from [python.org](https://www.python.org/downloads/) if needed.

### 2. Set Up Virtual Environment (Optional but Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate (Mac/Linux)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate

# Install any packages you need
pip install requests
```

### 3. Choose an Editor
- **VS Code** (recommended): Install Python extension
- **PyCharm**: Full-featured Python IDE
- **Sublime Text / Atom**: Lightweight options

### 4. Configure Your Editor
For VS Code:
- Install "Python" extension by Microsoft
- Enable type checking (Pylance)
- Enable auto-formatting (Black or autopep8)

## Quick Reference: C# to Python

| Concept | C# | Python |
|---------|----|---------|
| Variable declaration | `int x = 5;` | `x = 5` |
| Null | `null` | `None` |
| Boolean | `true`, `false` | `True`, `False` |
| String interpolation | `$"Hello {name}"` | `f"Hello {name}"` |
| Array/List | `List<int>` | `list[int]` (hint) |
| Dictionary | `Dictionary<K,V>` | `dict[K,V]` (hint) |
| Method | `public void Method()` | `def method():` |
| Constructor | `public MyClass()` | `def __init__(self):` |
| Property | `public int Age { get; set; }` | `@property` |
| Inheritance | `class Dog : Animal` | `class Dog(Animal):` |
| Interface | `interface IFoo` | `ABC` (abstract base class) |
| Exception handling | `try/catch/finally` | `try/except/finally` |
| File handling | `using (var f = ...)` | `with open(...) as f:` |
| Namespace | `using System;` | `import sys` |
| LINQ | `.Where().Select()` | List comprehensions |

## Common Pitfalls for C# Developers

1. **Indentation matters!** Use 4 spaces, not tabs
2. **No braces** - use colons and indentation
3. **`self` is explicit** in methods (like `this`, but required)
4. **Mutable default arguments** - don't use `def func(items=[]):`
5. **No true private members** - use `_` prefix by convention
6. **Variables have function scope**, not block scope
7. **Division** - `/` always returns float, use `//` for integer division

## Next Steps After This Course

Once you complete all chapters:

1. **Build a project**: Create a CLI tool, web scraper, or data analyzer
2. **Learn frameworks**:
   - **Web**: Flask or Django
   - **Data**: Pandas, NumPy
   - **Testing**: pytest
3. **Read Python docs**: [docs.python.org](https://docs.python.org)
4. **Explore advanced topics**:
   - Async/await (asyncio)
   - Type checking (mypy)
   - Decorators (advanced)
   - Metaclasses
   - Concurrency (threading, multiprocessing)

## Resources

- [Official Python Tutorial](https://docs.python.org/3/tutorial/)
- [PEP 8 Style Guide](https://pep8.org/)
- [Real Python](https://realpython.com/) - Tutorials and articles
- [Python Package Index (PyPI)](https://pypi.org/) - Third-party packages
- [Awesome Python](https://github.com/vinta/awesome-python) - Curated list of libraries

## Contributing

Found an error or want to improve an exercise? Contributions are welcome!

## License

This course is provided as-is for educational purposes.

---

Happy Learning! 🐍

*Remember: Python emphasizes readability and simplicity. When in doubt, choose the clearer, more explicit approach.*
