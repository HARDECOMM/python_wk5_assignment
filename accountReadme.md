# Activity 1: Create a Class

## Overview

This activity focuses on creating a class in Python to represent an accounting firm. The `AccountingFirm` class demonstrates how to encapsulate data and behavior related to an accounting business, making use of object-oriented programming principles.

## Core Concepts

### Object-Oriented Programming (OOP)

- **Encapsulation**: Bundling the data (attributes) and methods (functions) that manipulate the data into a single unit or class.
- **Classes and Objects**: A class is a blueprint for creating objects. An object is an instance of a class containing specific data.

### The `AccountingFirm` Class

- **Attributes**:
  - `name`: The name of the accounting firm.
  - `location`: The geographical location of the firm.
  - `number_of_employees`: The total count of employees working at the firm.
  - `services`: A list of services provided by the firm (e.g., Taxation, Auditing).

- **Methods**:
  - `__init__()`: A constructor that initializes the attributes when a new object is created.
  - `describe_firm()`: Prints a description of the firm, including its name and location.
  - `list_services()`: Iterates over the services list and prints each service offered by the firm.

## Class Diagram
+---------------------+
|        Start        |
+---------------------+
          |
          v
+---------------------+
|  Create Instance    |
|   of AccountingFirm |
+---------------------+
          |
          v
+---------------------+
| Call describe_firm()|
+---------------------+
          |
          v
+---------------------+
| Call list_services()|
+---------------------+
          |
          v
+---------------------+
|        End          |
+---------------------+