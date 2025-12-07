# Chapter 9: File I/O & Working with Files

## Reading Files

```python
# Basic file reading - read entire file
with open("data.txt", "r") as file:
    content = file.read()
    print(content)

# Read line by line
with open("data.txt", "r") as file:
    for line in file:
        print(line.strip())  # strip() removes newline

# Read all lines into a list
with open("data.txt", "r") as file:
    lines = file.readlines()
    # ['line1\n', 'line2\n', 'line3\n']

# Read specific number of characters
with open("data.txt", "r") as file:
    chunk = file.read(100)  # Read first 100 characters

# Read single line
with open("data.txt", "r") as file:
    first_line = file.readline()
    second_line = file.readline()
```

**C# comparison:**
```csharp
// C#
using System.IO;

// Read entire file
var content = File.ReadAllText("data.txt");

// Read all lines
var lines = File.ReadAllLines("data.txt");

// Read line by line
using var reader = new StreamReader("data.txt");
while (!reader.EndOfStream) {
    var line = reader.ReadLine();
}
```

## Writing Files

```python
# Write to file (overwrites existing content)
with open("output.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("Second line\n")

# Write multiple lines
lines = ["Line 1\n", "Line 2\n", "Line 3\n"]
with open("output.txt", "w") as file:
    file.writelines(lines)

# Append to file
with open("output.txt", "a") as file:
    file.write("Appended line\n")

# Write and read (r+)
with open("data.txt", "r+") as file:
    content = file.read()
    file.write("\nNew content")
```

**C# comparison:**
```csharp
// C#
// Write all text
File.WriteAllText("output.txt", "Hello, World!");

// Write all lines
File.WriteAllLines("output.txt", new[] { "Line 1", "Line 2" });

// Append
File.AppendAllText("output.txt", "Appended line\n");

// Using StreamWriter
using var writer = new StreamWriter("output.txt");
writer.WriteLine("Hello, World!");
```

## File Modes

```python
# File modes:
# 'r'  - Read (default) - error if file doesn't exist
# 'w'  - Write - creates new file or truncates existing
# 'a'  - Append - creates new file or appends to existing
# 'x'  - Exclusive creation - error if file exists
# 'r+' - Read and write
# 'w+' - Write and read (truncates)
# 'a+' - Append and read

# Binary mode (add 'b')
# 'rb' - Read binary
# 'wb' - Write binary
# 'ab' - Append binary

# Text mode (default, or add 't')
# 'rt' - Read text (same as 'r')

# Examples
with open("image.png", "rb") as file:  # Binary read
    data = file.read()

with open("output.bin", "wb") as file:  # Binary write
    file.write(b"\x00\x01\x02")

with open("new.txt", "x") as file:  # Exclusive create
    file.write("New file")
```

## Working with Paths

```python
# Using pathlib (recommended)
from pathlib import Path

# Create path
path = Path("folder/subfolder/file.txt")

# Check if exists
if path.exists():
    print("File exists")

# Check if file or directory
if path.is_file():
    print("It's a file")
if path.is_dir():
    print("It's a directory")

# Get parts
print(path.name)        # file.txt
print(path.stem)        # file
print(path.suffix)      # .txt
print(path.parent)      # folder/subfolder
print(path.absolute())  # Absolute path

# Create directory
Path("new_folder").mkdir(exist_ok=True)
Path("nested/folders").mkdir(parents=True, exist_ok=True)

# List files
for file in Path(".").iterdir():
    print(file)

# Glob pattern matching
for file in Path(".").glob("*.txt"):
    print(file)

for file in Path(".").rglob("*.py"):  # Recursive
    print(file)

# Join paths
path = Path("folder") / "subfolder" / "file.txt"

# Read/write using Path
path = Path("data.txt")
content = path.read_text()
path.write_text("New content")

lines = path.read_text().splitlines()
```

**C# comparison:**
```csharp
// C#
using System.IO;

var path = Path.Combine("folder", "subfolder", "file.txt");

if (File.Exists(path)) { }
if (Directory.Exists(path)) { }

var fileName = Path.GetFileName(path);
var extension = Path.GetExtension(path);
var directory = Path.GetDirectoryName(path);

Directory.CreateDirectory("new_folder");

foreach (var file in Directory.GetFiles(".", "*.txt")) { }
foreach (var file in Directory.GetFiles(".", "*.py", SearchOption.AllDirectories)) { }
```

## os and os.path (Legacy, but still common)

```python
import os

# Current directory
cwd = os.getcwd()

# Change directory
os.chdir("path/to/dir")

# List directory
files = os.listdir(".")

# Join paths
path = os.path.join("folder", "file.txt")

# Check existence
os.path.exists("file.txt")
os.path.isfile("file.txt")
os.path.isdir("folder")

# Split path
directory, filename = os.path.split("/path/to/file.txt")
name, extension = os.path.splitext("file.txt")

# Get file size
size = os.path.getsize("file.txt")

# Create/remove directory
os.mkdir("new_folder")
os.makedirs("nested/folders", exist_ok=True)
os.rmdir("folder")  # Empty directory only

# Remove file
os.remove("file.txt")

# Rename
os.rename("old.txt", "new.txt")

# Walk directory tree
for root, dirs, files in os.walk("."):
    for file in files:
        print(os.path.join(root, file))
```

## CSV Files

```python
import csv

# Read CSV
with open("data.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)  # ['col1', 'col2', 'col3']

# Read CSV as dictionary
with open("data.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row)  # {'header1': 'value1', 'header2': 'value2'}

# Write CSV
data = [
    ["Name", "Age", "City"],
    ["Alice", 30, "NYC"],
    ["Bob", 25, "LA"]
]

with open("output.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

# Write CSV from dictionaries
data = [
    {"name": "Alice", "age": 30, "city": "NYC"},
    {"name": "Bob", "age": 25, "city": "LA"}
]

with open("output.csv", "w", newline="") as file:
    fieldnames = ["name", "age", "city"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(data)
```

**C# comparison:**
```csharp
// C# - No built-in CSV, use library like CsvHelper
using CsvHelper;

using var reader = new StreamReader("data.csv");
using var csv = new CsvReader(reader, CultureInfo.InvariantCulture);
var records = csv.GetRecords<MyClass>().ToList();
```

## JSON Files

```python
import json

# Write JSON
data = {
    "name": "Alice",
    "age": 30,
    "hobbies": ["reading", "coding"]
}

with open("data.json", "w") as file:
    json.dump(data, file, indent=2)

# Read JSON
with open("data.json", "r") as file:
    data = json.load(file)

# JSON string to/from dict
json_str = json.dumps(data, indent=2)
data_back = json.loads(json_str)

# Custom serialization
from datetime import datetime

class DateEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.isoformat()
        return super().default(obj)

data = {"date": datetime.now()}
json_str = json.dumps(data, cls=DateEncoder)
```

**C# comparison:**
```csharp
// C#
using System.Text.Json;

var data = new { Name = "Alice", Age = 30 };

// Write JSON
var json = JsonSerializer.Serialize(data, new JsonSerializerOptions {
    WriteIndented = true
});
File.WriteAllText("data.json", json);

// Read JSON
var jsonString = File.ReadAllText("data.json");
var data = JsonSerializer.Deserialize<MyClass>(jsonString);
```

## Temporary Files

```python
import tempfile

# Temporary file (auto-deleted)
with tempfile.TemporaryFile(mode="w+") as temp:
    temp.write("Temporary data")
    temp.seek(0)
    data = temp.read()
# File is deleted here

# Named temporary file
with tempfile.NamedTemporaryFile(mode="w", delete=False) as temp:
    temp.write("Data")
    temp_name = temp.name

# Use the file
with open(temp_name, "r") as file:
    data = file.read()

# Clean up
import os
os.remove(temp_name)

# Temporary directory
with tempfile.TemporaryDirectory() as temp_dir:
    # Use temp_dir
    file_path = os.path.join(temp_dir, "file.txt")
    with open(file_path, "w") as f:
        f.write("Data")
# Directory and contents deleted here
```

## File Compression

```python
import gzip
import zipfile
import shutil

# Gzip
# Write compressed file
with gzip.open("file.txt.gz", "wt") as file:
    file.write("Compressed content")

# Read compressed file
with gzip.open("file.txt.gz", "rt") as file:
    content = file.read()

# Zip files
# Create zip archive
with zipfile.ZipFile("archive.zip", "w") as zipf:
    zipf.write("file1.txt")
    zipf.write("file2.txt")

# Read zip archive
with zipfile.ZipFile("archive.zip", "r") as zipf:
    zipf.extractall("output_folder")
    # Or extract single file
    zipf.extract("file1.txt")
    # List files
    print(zipf.namelist())

# Copy files
shutil.copy("source.txt", "destination.txt")
shutil.copytree("source_folder", "dest_folder")
```

## Exercises

Create a file `chapter_09_exercises.py`:

### Exercise 1: Basic File I/O
- Create a file "numbers.txt" with numbers 1-10 (one per line)
- Read the file and calculate the sum

### Exercise 2: CSV Processing
- Create a CSV file with student data (name, grade)
- Read it and calculate the average grade
- Write students with grade > 80 to a new CSV

### Exercise 3: JSON Configuration
- Create a config dict with settings
- Save it to JSON
- Load it back and print

### Exercise 4: Directory Operations
Using pathlib:
- Create a directory structure: project/src, project/tests
- Create empty files in each directory
- List all files recursively

### Exercise 5: Log File Analyzer
- Create a function that reads a log file
- Counts occurrences of "ERROR" and "WARNING"
- Returns the counts

### Exercise 6: File Backup
- Write a function that copies a file with timestamp
- Example: backup("data.txt") → "data_2024-01-15_14-30-00.txt"

## Key Takeaways

1. Always use `with` statement for file operations
2. Use `pathlib.Path` for modern path handling
3. File modes: `r` (read), `w` (write), `a` (append), `b` (binary)
4. `read()` reads entire file, `readline()` reads one line
5. `write()` writes string, `writelines()` writes list
6. Use `json` module for JSON files
7. Use `csv` module for CSV files
8. `Path.glob()` for pattern matching
9. Temporary files with `tempfile` module
10. Always handle encoding (default is UTF-8)

Next: Chapter 10 - Pythonic Patterns & Best Practices
