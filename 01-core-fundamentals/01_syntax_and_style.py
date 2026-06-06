"""
01 — Syntax & code style (PEP 8 basics)

Run: python3 01_syntax_and_style.py
"""

# Python uses INDENTATION (4 spaces) for blocks — not braces.
if True:
    print("This line is inside the if block")

# Single-line comments start with #
# Docstrings (like this file header) document modules/functions.

# Naming: snake_case for variables and functions
user_name = "Moksh"
MAX_RETRIES = 3  # constants often UPPER_SNAKE_CASE

# One statement per line is preferred
total = 10 + 20
print("total =", total)

# Multiple values on one line (ok for simple cases)
x, y, z = 1, 2, 3
print(f"x={x}, y={y}, z={z}")

# Line length: keep under ~88 chars when you can (PEP 8 guideline)
