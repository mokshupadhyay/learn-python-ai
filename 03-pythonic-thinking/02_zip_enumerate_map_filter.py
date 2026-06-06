"""zip, enumerate, map, filter, reduce. Run: python3 02_zip_enumerate_map_filter.py"""

from functools import reduce

names = ["Alice", "Bob", "Carol"]
scores = [88, 72, 91]

# zip — pair items from multiple iterables
print("zip:")
for name, score in zip(names, scores):
    print(f"  {name}: {score}")

# enumerate — index + value
print(r"\enumerate:")
for i, name in enumerate(names, start=1):
    print(f"  {i}. {name}")

# map — apply function to each item
doubled = list(map(lambda x: x * 2, [1, 2, 3]))
print("\nmap double:", doubled)

# filter — keep items where function returns True
evens = list(filter(lambda x: x % 2 == 0, range(10)))
print("filter evens:", evens)

# reduce — fold to single value
total = reduce(lambda acc, x: acc + x, [1, 2, 3, 4])
print("reduce sum:", total)
