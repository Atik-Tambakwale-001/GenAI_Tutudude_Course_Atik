# Python Object-Oriented Programming (OOP)

A structured collection of Python Object-Oriented Programming (OOP) exercises and a mini inventory management project, organized across 7 progressive tasks.

## Repository Structure

```text
Python_Object_Oriented_Programming_OOP/
├── GenAI-Task1-AtikTambakwale/
│   └── basic_class_and_object_creation.py
├── GenAI-Task2-AtikTambakwale/
│   └── constructor_and_encapsulation.py
├── GenAI-Task3-AtikTambakwale/
│   └── inheritance_single_level.py
├── GenAI-Task4-AtikTambakwale/
│   └── polymorphism.py
├── GenAI-Task5-AtikTambakwale/
│   └── abstraction_class.py
├── GenAI-Task6-AtikTambakwale/
│   └── magics_methods_and_operator_overloading.py
├── GenAI-Task7-AtikTambakwale/
│   └── simple_inventory_system.py
└── ReadMe.md
```

---

## Prerequisites

- **Python 3.x** (no external packages required; uses only the Python standard library, including `abc` in Task 5).

---

## Task Overview

| Task | File | OOP Concept | Key Classes |
| :--- | :--- | :--- | :--- |
| Task 1 | [`basic_class_and_object_creation.py`](./GenAI-Task1-AtikTambakwale/basic_class_and_object_creation.py) | Classes & Objects | `Product` |
| Task 2 | [`constructor_and_encapsulation.py`](./GenAI-Task2-AtikTambakwale/constructor_and_encapsulation.py) | Constructors & Encapsulation | `Product` |
| Task 3 | [`inheritance_single_level.py`](./GenAI-Task3-AtikTambakwale/inheritance_single_level.py) | Single-Level Inheritance | `Product`, `ElectronicProduct` |
| Task 4 | [`polymorphism.py`](./GenAI-Task4-AtikTambakwale/polymorphism.py) | Polymorphism & Method Overriding | `Product`, `Laptop`, `Mobile` |
| Task 5 | [`abstraction_class.py`](./GenAI-Task5-AtikTambakwale/abstraction_class.py) | Abstraction (`ABC` & `@abstractmethod`) | `Payment`, `CreditsCardPayment`, `UPIPayment` |
| Task 6 | [`magics_methods_and_operator_overloading.py`](./GenAI-Task6-AtikTambakwale/magics_methods_and_operator_overloading.py) | Magic Methods & Operator Overloading | `Product` |
| Task 7 | [`simple_inventory_system.py`](./GenAI-Task7-AtikTambakwale/simple_inventory_system.py) | Combined OOP Mini Project | `Product`, `Inventory`, `Store` |

---

## Detailed Breakdown

### Task 1: Basic Class and Object Creation
- **File:** `GenAI-Task1-AtikTambakwale/basic_class_and_object_creation.py`
- **Concepts:** Defining a class, initializing instance attributes with `__init__`, creating objects, and calling instance methods.
- **Implementation:**
  - `Product(name, price, category)`: Stores `name`, `price`, and `category`.
  - `get_info()`: Returns a formatted summary string (`Product: <name> | Category: <category> | Price: ₹<price>`).
  - `apply_discounted(percent)`: Calculates an adjusted price using `self.price + self.price * (percent / 100)`.
  - Instantiates two `Product` objects (`"Watch"` and `"TV"`), prints their details, and invokes `apply_discounted(30)`.

### Task 2: Constructor and Encapsulation
- **File:** `GenAI-Task2-AtikTambakwale/constructor_and_encapsulation.py`
- **Concepts:** Data hiding using private attributes (`__price`) and controlled access via getter and setter methods.
- **Implementation:**
  - `Product(price)`: Initializes the private attribute `self.__price`.
  - `get_price()`: Returns the current private price string.
  - `set_price(new_price)`: Updates `self.__price` (with a `new_price > 0` check) and returns the updated price message.
  - Demonstrates creating `Product(150)`, reading the price, and updating it to `40`.

### Task 3: Single-Level Inheritance
- **File:** `GenAI-Task3-AtikTambakwale/inheritance_single_level.py`
- **Concepts:** Inheriting attributes and methods from a parent class, calling `super().__init__()`, and overriding parent methods.
- **Implementation:**
  - `Product(name, price, category)`: Parent class with `get_info()` and `apply_discounted(percent)`.
  - `ElectronicProduct(Product)`: Child class that inherits `name`, `price`, and `category` via `super().__init__()`, adds `warranty_info`, and overrides `get_info()` to include warranty duration in years.

### Task 4: Polymorphism
- **File:** `GenAI-Task4-AtikTambakwale/polymorphism.py`
- **Concepts:** Runtime polymorphism via method overriding across multiple subclasses sharing a common interface.
- **Implementation:**
  - `Product`: Base class defining `get_info()` and `apply_discounted(percent)`.
  - `Laptop(Product)`: Adds `laptop_type` and overrides `get_info()`.
  - `Mobile(Product)`: Adds `brand` and overrides `get_info()`.
  - Stores instances of `Product`, `Laptop`, and `Mobile` in a list and iterates over them, calling `get_info()` polymorphically.

### Task 5: Abstraction
- **File:** `GenAI-Task5-AtikTambakwale/abstraction_class.py`
- **Concepts:** Abstract Base Classes (`ABC`) and `@abstractmethod` from Python's `abc` module to enforce a contract on subclasses.
- **Implementation:**
  - `Payment(ABC)`: Abstract class declaring `@abstractmethod def process_payment(self, amount)`.
  - `CreditsCardPayment(Payment)`: Implements `process_payment(amount)` for credit card payments.
  - `UPIPayment(Payment)`: Implements `process_payment(amount)` for PhonePe UPI payments.
  - Instantiates both concrete classes and processes sample amounts (`1000` and `500`).

### Task 6: Magic Methods and Operator Overloading
- **File:** `GenAI-Task6-AtikTambakwale/magics_methods_and_operator_overloading.py`
- **Concepts:** Dunder (magic) methods (`__init__`, `__add__`, `__str__`) and operator overloading (`+`).
- **Implementation:**
  - `Product(name, price, category)`:
    - `__add__(self, other)`: Overloads `+` to combine two `Product` objects into a new `Product` (joining `name` and `category` with `" & "`, and summing `price`).
    - `__str__(self)`: Returns a human-readable string representation when passed to `print()`.
  - Creates `"TV"` and `"Shirt"` products, combines them with `product1 + product2`, and prints all three objects.

### Task 7: Simple Inventory System
- **File:** `GenAI-Task7-AtikTambakwale/simple_inventory_system.py`
- **Concepts:** Combining multiple classes (`Product`, `Inventory`, `Store`), object composition, list management, and interactive CLI input.
- **Implementation:**
  - `Product(name, price, category)`: Represents an item with `get_info()` and `apply_discounted(percent)`.
  - `Inventory(products=[])`: Manages a list of `Product` objects with `add_product(product)`, `remove_product(name)` (case-insensitive match), `get_total_value()`, and `show_all_product()`.
  - `Store(store_name)`: Owns an `Inventory` instance and provides `add_new_product()` (interactive `input()` for name, integer price, and category) and `show_summary()` (displays total product count and total inventory value in ₹).
  - **Main Flow:** Creates `Store("Atik General Store")`, adds 3 initial products (`Laptop`, `Mobile`, `Shoes`), lists products, prints total inventory value, applies a 10% discount on `Laptop`, removes `"Shoes"`, displays the store summary, prompts the user to enter a new product, and prints the updated inventory and summary.

---

## How to Run

Run any task script individually using Python from the repository root:

```bash
python GenAI-Task1-AtikTambakwale/basic_class_and_object_creation.py
python GenAI-Task2-AtikTambakwale/constructor_and_encapsulation.py
python GenAI-Task3-AtikTambakwale/inheritance_single_level.py
python GenAI-Task4-AtikTambakwale/polymorphism.py
python GenAI-Task5-AtikTambakwale/abstraction_class.py
python GenAI-Task6-AtikTambakwale/magics_methods_and_operator_overloading.py
python GenAI-Task7-AtikTambakwale/simple_inventory_system.py
```

> **Note:** `simple_inventory_system.py` prompts for interactive terminal input (`Product Name`, `Product Price`, and `Product Category`) during execution.
