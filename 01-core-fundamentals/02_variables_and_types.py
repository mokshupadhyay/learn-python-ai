"""
02 — Variables, data types, type casting

Run: python3 02_variables_and_types.py
"""

# --- Basic types ---
age = 25                    # int
price = 19.99               # float
name = "Python"             # str
is_active = True            # bool
nothing = None              # NoneType

print("Types:")
print(type(age), type(price), type(name), type(is_active), type(nothing))

# --- Type casting (conversion) ---
text_number = "42"
as_int = int(text_number)
as_float = float(text_number)
as_str = str(age)
as_bool = bool(1)           # non-zero → True; 0 and "" → False

print("\nCasting '42':")
print("int:", as_int, "| float:", as_float)
print("str(25):", as_str, "| bool(1):", as_bool)

# --- Checking types ---
print("\nisinstance checks:")
print(isinstance(name, str))   # True
print(isinstance(age, int))    # True

# --- Dynamic typing: same variable, new type later ---
value = 100
print("\nvalue starts as:", value, type(value))
value = "now a string"
print("value becomes:", value, type(value))
