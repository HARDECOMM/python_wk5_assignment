# Polymorphism in Object-Oriented Programming

## Overview

Polymorphism is a key concept in object-oriented programming (OOP) that allows methods to do different things based on the object that it is acting upon. It enables objects of different classes to be treated as objects of a common superclass.

## Example Classes

In this example, we have a base class `Vehicle` and three subclasses: `Car`, `Plane`, and `Boat`. Each subclass implements the `move` method differently.

### Class Structure

+---------------------+
|        Start        |
+---------------------+
          |
          v
+---------------------+
| Create Vehicle List |
|  (Car, Plane, Boat) |
+---------------------+
          |
          v
+---------------------+
|     Iterate Over    |
|   Vehicle Instances |
+---------------------+
          |
          v
+---------------------+
|   Call move() for   |
|   Each Vehicle Type |
+---------------------+
          |
          v
+---------------------+
|        End          |
+---------------------+