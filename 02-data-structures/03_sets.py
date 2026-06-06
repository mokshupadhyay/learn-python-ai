"""Sets — unordered, unique items. Run: python3 03_sets.py"""

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print("set a:", a, "| set b:", b)

print("union:", a | b)
print("intersection:", a & b)
print("difference a-b:", a - b)
print("symmetric diff:", a ^ b)

# Remove duplicates from a list
raw = [1, 2, 2, 3, 3, 3]
unique = list(set(raw))
print("unique from list:", unique)

# set from string (unique characters)
print("unique chars in 'hello':", set("hello"))

a.add(5)
a.discard(99)   # no error if missing
print("after add(5):", a)
