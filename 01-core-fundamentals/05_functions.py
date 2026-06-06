"""
05 — Functions: def, arguments, return

Run: python3 05_functions.py
"""

def add(a, b):
    """Add two numbers and return the result."""
    return a + b

print("add(3, 5) =", add(3, 5))

# Default arguments
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Alice"))
print(greet("Bob", "Hi"))

# Keyword arguments (order doesn't matter)
print(greet(greeting="Hey", name="Carol"))

# Positional-only vs keyword-only (Python 3.8+)
def divide(a, b, /, *, round_to=None):
    result = a / b
    return round(result, round_to) if round_to else result

print("divide(10, 3, round_to=2) =", divide(10, 3, round_to=2))

# Multiple return values (actually returns a tuple)
def min_max(numbers):
    return min(numbers), max(numbers)

lo, hi = min_max([4, 1, 9, 3])
print(f"min={lo}, max={hi}")

# Function as a variable
operation = add
print("operation(10, 20) =", operation(10, 20))
