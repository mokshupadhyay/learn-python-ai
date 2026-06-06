"""Inheritance & polymorphism. Run: python3 02_inheritance.py"""

class Animal:
    def speak(self):
        return "..."

class Cat(Animal):
    def speak(self):
        return "Meow"

class Cow(Animal):
    def speak(self):
        return "Moo"

def animal_sound(animal: Animal):
    print(animal.speak())  # polymorphism — same call, different behavior

animals = [Cat(), Cow(), Animal()]
for a in animals:
    animal_sound(a)

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

mgr = Manager("Alice", 90000, 8)
print(f"\n{mgr.name} manages {mgr.team_size} people, salary={mgr.salary}")
