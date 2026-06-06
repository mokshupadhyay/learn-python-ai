"""Tuples — ordered, IMMUTABLE. Run: python3 02_tuples.py"""

point = (3, 4)
print("tuple:", point)
print("x:", point[0], "y:", point[1])

# Unpacking
x, y = point
print(f"unpacked x={x}, y={y}")

# Single-element tuple needs a trailing comma
single = (42,)
print("single tuple:", single, type(single))

# Named access via indices — or use dataclass/namedtuple later
rgb = (255, 128, 0)
r, g, b = rgb
print(f"color RGB: ({r}, {g}, {b})")

# Tuples as dict keys (lists cannot — lists are mutable)
locations = {(0, 0): "origin", (1, 2): "point A"}
print("locations:", locations)
