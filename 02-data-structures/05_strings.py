"""Strings — immutable text. Run: python3 05_strings.py"""

text = "  Hello, Python!  "
print("original:", repr(text))
print("lower:", text.lower())
print("strip:", repr(text.strip()))
print("replace:", text.replace("Python", "World"))

# Indexing & slicing (like lists, but CANNOT assign text[0] = 'x')
word = "Python"
print("\nword:", word)
print("first char:", word[0])
print("slice [1:4]:", word[1:4])
print("reverse:", word[::-1])

# Split & join
csv_line = "Alice,28,Delhi"
parts = csv_line.split(",")
print("\nsplit:", parts)
print("join:", " | ".join(parts))

# f-string formatting
price = 19.5
qty = 3
print(f"\nTotal: ${price * qty:.2f}")

# Common checks
email = "user@example.com"
print("ends with .com?", email.endswith(".com"))
print("is digit '42'?", "42".isdigit())
