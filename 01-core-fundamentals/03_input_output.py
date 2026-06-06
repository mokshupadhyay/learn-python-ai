"""
03 — Input & output

Run: python3 03_input_output.py

This file uses HARDCODED inputs so you can run without typing.
See the bottom section for real input() examples (commented out).
"""

# --- OUTPUT with print ---
print("Hello, World!")
print("Name:", "Alice", "Score:", 95)

# sep and end control formatting
print("a", "b", "c", sep="-")       # a-b-c
print("no newline", end=" → ")
print("continues on same line")

# --- f-strings (preferred for formatting) ---
name = "Bob"
score = 87.456
print(f"\n{f'{name} scored {score:.1f} points'}")  # one decimal place

# --- .format() and % (older styles, still seen in legacy code) ---
print("Hello, {}! You have {} messages.".format(name, 3))
print("Pi ≈ %.2f" % 3.14159)

# --- Simulated INPUT (pretend user typed these) ---
simulated_inputs = {
    "name": "Carol",
    "age": "22",
    "height": "5.6",
}

user_name = simulated_inputs["name"]
user_age = int(simulated_inputs["age"])       # always cast input — input() returns str
user_height = float(simulated_inputs["height"])

print(f"\nSimulated input → name={user_name}, age={user_age}, height={user_height}")

# --- Docstrings on functions ---
def greet(person: str) -> str:
    """Return a greeting for person."""
    return f"Hi, {person}!"

print(greet("Dave"))

# --- Real interactive input (uncomment to try in terminal) ---
# name = input("Enter your name: ")
# age = int(input("Enter your age: "))
# print(f"Hello {name}, you are {age} years old.")
