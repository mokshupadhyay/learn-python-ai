"""
06 — Lambda functions (small anonymous functions)

Run: python3 06_lambda.py
"""

# syntax: lambda arguments: expression
square = lambda x: x ** 2
print("square(5) =", square(5))

add = lambda a, b: a + b
print("add(3, 7) =", add(3, 7))

# Common use: sorting with a key
students = [("Alice", 88), ("Bob", 72), ("Carol", 95)]
by_score = sorted(students, key=lambda s: s[1], reverse=True)
print("Sorted by score:", by_score)

# With map/filter (more in module 03)
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda n: n * 2, numbers))
evens = list(filter(lambda n: n % 2 == 0, numbers))
print("doubled:", doubled)
print("evens:", evens)
