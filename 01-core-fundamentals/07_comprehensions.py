"""
07 — Comprehensions: list, dict, set

Run: python3 07_comprehensions.py
"""

# List comprehension
squares = [x ** 2 for x in range(1, 6)]
print("squares:", squares)

evens = [x for x in range(10) if x % 2 == 0]
print("evens:", evens)

# Dict comprehension
word = "hello"
char_count = {ch: word.count(ch) for ch in word}
print("char_count:", char_count)

# Set comprehension (unique values)
words = ["apple", "apricot", "banana", "avocado"]
starts_with_a = {w[0] for w in words if w.startswith("a")}
print("first letters (a-words):", starts_with_a)

# Nested comprehension (read inside-out)
matrix = [[1, 2], [3, 4], [5, 6]]
flat = [num for row in matrix for num in row]
print("flattened:", flat)
