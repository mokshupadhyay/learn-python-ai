"""Dictionaries — key → value mapping. Run: python3 04_dictionaries.py"""

user = {
    "id": 1,
    "name": "Alice",
    "age": 28,
    "city": "Delhi",
}

print("user:", user)
print("name:", user["name"])
print("safe get:", user.get("email", "not provided"))

user["email"] = "alice@example.com"
print("after adding email:", user)

print("\nKeys:", list(user.keys()))
print("Values:", list(user.values()))

for key, value in user.items():
    print(f"  {key} → {value}")

# Dict from two lists
keys = ["a", "b", "c"]
vals = [1, 2, 3]
mapped = dict(zip(keys, vals))
print("\nfrom zip:", mapped)

# Counting with dict
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
print("word counts:", counts)
