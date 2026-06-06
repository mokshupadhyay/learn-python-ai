"""Classes & objects. Run: python3 01_classes_and_objects.py"""

class Dog:
    species = "Canis familiaris"  # class variable (shared)

    def __init__(self, name, age):
        self.name = name          # instance variable
        self.age = age

    def bark(self):
        return f"{self.name} says woof!"

    def birthday(self):
        self.age += 1

dog1 = Dog("Rex", 3)
dog2 = Dog("Luna", 5)

print(dog1.bark())
print(f"{dog2.name} is {dog2.age} years old")
print("Species:", Dog.species)

dog1.birthday()
print(f"After birthday, {dog1.name} is {dog1.age}")
