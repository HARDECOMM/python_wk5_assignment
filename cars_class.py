# Activity 2: Polymorphism Challenge

class Vehicle:
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing ⛵")

# Create instances of the classes
car = Car()
plane = Plane()
boat = Boat()

# Demonstrate polymorphism
vehicles = [car, plane, boat]

for vehicle in vehicles:
    vehicle.move()