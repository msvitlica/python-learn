# Chapter 6: Classes & Object-Oriented Programming

## Basic Class Syntax

```python
# Basic class
class Person:
    def __init__(self, name, age):
        self.name = name  # Instance variable
        self.age = age

    def greet(self):
        return f"Hello, I'm {self.name}"

# Create instance
person = Person("Alice", 30)
print(person.name)       # Alice
print(person.greet())    # Hello, I'm Alice
```

**Key differences from C#:**
- `__init__` is the constructor (not class name)
- `self` is explicit (like `this` in C#, but required as first parameter)
- No `new` keyword needed
- No access modifiers (public/private) by convention only

**C# comparison:**
```csharp
// C#
public class Person {
    public string Name { get; set; }
    public int Age { get; set; }

    public Person(string name, int age) {
        Name = name;
        Age = age;
    }

    public string Greet() {
        return $"Hello, I'm {Name}";
    }
}

var person = new Person("Alice", 30);
```

## Instance vs Class Variables

```python
class Dog:
    # Class variable (shared by all instances)
    species = "Canis familiaris"

    def __init__(self, name, age):
        # Instance variables (unique to each instance)
        self.name = name
        self.age = age

dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)

print(dog1.species)  # Canis familiaris
print(dog2.species)  # Canis familiaris

# Modify class variable
Dog.species = "Dog"
print(dog1.species)  # Dog (affects all instances)
```

**C# comparison:**
```csharp
// C#
public class Dog {
    public static string Species = "Canis familiaris";  // Static/class field
    public string Name { get; set; }  // Instance property
    public int Age { get; set; }
}
```

## Encapsulation (Private Members)

Python has no true private members, only conventions.

```python
class BankAccount:
    def __init__(self, balance):
        self._balance = balance        # Protected (convention: single underscore)
        self.__account_id = "123456"   # Private (name mangling: double underscore)

    def get_balance(self):
        return self._balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount

    def __generate_statement(self):  # Private method
        return f"Balance: {self._balance}"

account = BankAccount(1000)
print(account._balance)           # Works, but shouldn't access directly (convention)
# print(account.__account_id)     # AttributeError
print(account._BankAccount__account_id)  # Can still access via name mangling

# Better: Use properties
```

**C# comparison:**
```csharp
// C#
public class BankAccount {
    private decimal _balance;
    private string _accountId;

    public decimal GetBalance() => _balance;

    private string GenerateStatement() => $"Balance: {_balance}";
}
```

## Properties

```python
class Person:
    def __init__(self, name, age):
        self._name = name
        self._age = age

    # Property getter
    @property
    def name(self):
        return self._name

    # Property setter
    @name.setter
    def name(self, value):
        if not value:
            raise ValueError("Name cannot be empty")
        self._name = value

    # Property with validation
    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value

    # Read-only property (no setter)
    @property
    def is_adult(self):
        return self._age >= 18

# Usage (looks like attributes)
person = Person("Alice", 30)
print(person.name)    # Uses getter
person.name = "Bob"   # Uses setter
person.age = -5       # Raises ValueError
print(person.is_adult)  # True
# person.is_adult = False  # AttributeError (no setter)
```

**C# comparison:**
```csharp
// C#
public class Person {
    private string _name;
    private int _age;

    public string Name {
        get => _name;
        set {
            if (string.IsNullOrEmpty(value))
                throw new ArgumentException("Name cannot be empty");
            _name = value;
        }
    }

    public int Age {
        get => _age;
        set {
            if (value < 0)
                throw new ArgumentException("Age cannot be negative");
            _age = value;
        }
    }

    public bool IsAdult => _age >= 18;  // Read-only property
}
```

## Class Methods and Static Methods

```python
class MathUtils:
    pi = 3.14159

    def __init__(self, value):
        self.value = value

    # Instance method (needs self)
    def double(self):
        return self.value * 2

    # Class method (receives class as first arg)
    @classmethod
    def from_string(cls, value_str):
        # Alternative constructor
        return cls(int(value_str))

    @classmethod
    def get_pi(cls):
        return cls.pi

    # Static method (no self or cls)
    @staticmethod
    def add(a, b):
        return a + b

# Usage
util = MathUtils(5)
print(util.double())                 # 10 (instance method)

util2 = MathUtils.from_string("10")  # Alternative constructor
print(util2.value)                   # 10

print(MathUtils.get_pi())            # 3.14159 (class method)
print(MathUtils.add(3, 4))           # 7 (static method)
```

**C# comparison:**
```csharp
// C#
public class MathUtils {
    public static double Pi = 3.14159;
    public int Value { get; set; }

    public MathUtils(int value) {
        Value = value;
    }

    // Instance method
    public int Double() => Value * 2;

    // Factory method (similar to classmethod)
    public static MathUtils FromString(string valueStr) {
        return new MathUtils(int.Parse(valueStr));
    }

    // Static method
    public static int Add(int a, int b) => a + b;
}
```

## Inheritance

```python
# Base class
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Some sound"

# Derived class
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)  # Call parent constructor
        self.breed = breed

    def speak(self):  # Override
        return "Woof!"

    def fetch(self):
        return f"{self.name} is fetching"

# Multiple inheritance
class Pet:
    def __init__(self, owner):
        self.owner = owner

class PetDog(Dog, Pet):
    def __init__(self, name, breed, owner):
        Dog.__init__(self, name, breed)
        Pet.__init__(self, owner)

dog = Dog("Buddy", "Golden Retriever")
print(dog.name)      # Buddy
print(dog.speak())   # Woof!
print(dog.fetch())   # Buddy is fetching

# Check type
print(isinstance(dog, Dog))     # True
print(isinstance(dog, Animal))  # True
print(isinstance(dog, Pet))     # False

# Check subclass
print(issubclass(Dog, Animal))  # True
```

**C# comparison:**
```csharp
// C#
public class Animal {
    public string Name { get; set; }

    public Animal(string name) {
        Name = name;
    }

    public virtual string Speak() => "Some sound";
}

public class Dog : Animal {
    public string Breed { get; set; }

    public Dog(string name, string breed) : base(name) {
        Breed = breed;
    }

    public override string Speak() => "Woof!";

    public string Fetch() => $"{Name} is fetching";
}

// C# doesn't support multiple inheritance (uses interfaces instead)
```

## Abstract Classes

```python
from abc import ABC, abstractmethod

class Shape(ABC):  # Abstract base class
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    # Concrete method (not abstract)
    def describe(self):
        return f"A shape with area {self.area()}"

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

# shape = Shape()  # TypeError: Can't instantiate abstract class
rect = Rectangle(5, 3)
print(rect.area())       # 15
print(rect.describe())   # A shape with area 15
```

**C# comparison:**
```csharp
// C#
public abstract class Shape {
    public abstract double Area();
    public abstract double Perimeter();

    public string Describe() {
        return $"A shape with area {Area()}";
    }
}

public class Rectangle : Shape {
    public double Width { get; set; }
    public double Height { get; set; }

    public override double Area() => Width * Height;
    public override double Perimeter() => 2 * (Width + Height);
}
```

## Special Methods (Magic Methods / Dunder Methods)

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # String representation (like ToString())
    def __str__(self):
        return f"Point({self.x}, {self.y})"

    def __repr__(self):
        return f"Point(x={self.x}, y={self.y})"

    # Comparison operators
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __lt__(self, other):
        return (self.x, self.y) < (other.x, other.y)

    # Arithmetic operators
    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    # Length
    def __len__(self):
        return 2

    # Indexing
    def __getitem__(self, index):
        if index == 0:
            return self.x
        elif index == 1:
            return self.y
        raise IndexError()

p1 = Point(1, 2)
p2 = Point(3, 4)

print(str(p1))      # Point(1, 2)
print(p1 == p2)     # False
print(p1 < p2)      # True
p3 = p1 + p2        # Point(4, 6)
print(len(p1))      # 2
print(p1[0])        # 1
```

Common special methods:
- `__init__`: Constructor
- `__str__`: User-friendly string (print, str())
- `__repr__`: Developer-friendly string (repr())
- `__eq__`, `__ne__`, `__lt__`, `__le__`, `__gt__`, `__ge__`: Comparisons
- `__add__`, `__sub__`, `__mul__`, `__truediv__`: Arithmetic
- `__len__`: Length
- `__getitem__`, `__setitem__`: Indexing
- `__call__`: Make object callable

**C# comparison:**
```csharp
// C#
public class Point {
    public int X { get; set; }
    public int Y { get; set; }

    public override string ToString() => $"Point({X}, {Y})";

    public override bool Equals(object obj) { ... }

    public static Point operator +(Point p1, Point p2) {
        return new Point { X = p1.X + p2.X, Y = p1.Y + p2.Y };
    }

    public int this[int index] {
        get => index == 0 ? X : Y;
    }
}
```

## Dataclasses (Python 3.7+)

Simplified class creation for data containers.

```python
from dataclasses import dataclass

@dataclass
class Person:
    name: str
    age: int
    email: str = ""  # Default value

    def greet(self):
        return f"Hello, I'm {self.name}"

# Automatically generates __init__, __repr__, __eq__, etc.
person = Person("Alice", 30)
print(person)  # Person(name='Alice', age=30, email='')

person2 = Person("Alice", 30)
print(person == person2)  # True (auto-generated __eq__)

# Frozen (immutable) dataclass
@dataclass(frozen=True)
class Point:
    x: int
    y: int

point = Point(1, 2)
# point.x = 5  # FrozenInstanceError
```

**C# comparison:**
```csharp
// C# record (C# 9+)
public record Person(string Name, int Age, string Email = "");

var person = new Person("Alice", 30);
Console.WriteLine(person);  // Person { Name = Alice, Age = 30, Email =  }

var person2 = new Person("Alice", 30);
Console.WriteLine(person == person2);  // True (value equality)
```

## Exercises

Create a file `chapter_06_exercises.py`:

### Exercise 1: Basic Class
Create a `Car` class with:
- Properties: make, model, year
- Method: `display_info()` that prints car details

### Exercise 2: Bank Account
Create a `BankAccount` class with:
- Private balance (use property)
- Methods: deposit, withdraw, get_balance
- Validation (no negative deposits/withdrawals, can't overdraw)

### Exercise 3: Inheritance
Create:
- Base class `Employee` with name and salary
- Derived class `Manager` with additional `team_size`
- Override a method in Manager

### Exercise 4: Rectangle Class
Create a `Rectangle` class with:
- Properties: width, height
- Methods: area(), perimeter()
- Implement `__str__` and `__eq__`

### Exercise 5: Dataclass
Create a `Product` dataclass with: name, price, quantity.
Create a few instances and test equality.

### Exercise 6: Abstract Class
Create an abstract `Vehicle` class with abstract methods `start()` and `stop()`.
Implement `Car` and `Motorcycle` classes.

## Key Takeaways

1. Use `__init__` for constructor, `self` is explicit
2. No true private members (use `_` prefix by convention)
3. Use `@property` for getters/setters
4. `@classmethod` for alternative constructors
5. `@staticmethod` for utility functions
6. Python supports multiple inheritance
7. Special methods (dunder methods) define operator behavior
8. Use `@dataclass` for simple data containers
9. `super()` calls parent class methods
10. No interfaces (use abstract base classes)

Next: Chapter 7 - Modules & Packages
