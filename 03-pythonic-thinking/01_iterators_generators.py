"""Iterators & generators. Run: python3 01_iterators_generators.py"""

# Iterator: object with __iter__ and __next__
nums = iter([10, 20, 30])
print(next(nums))
print(next(nums))

# Generator function — lazy, memory-efficient
def count_up_to(n):
    current = 1
    while current <= n:
        yield current
        current += 1

print("\nGenerator:")
for i in count_up_to(5):
    print(i, end=" ")
print()

# Generator expression (like list comp but lazy)
squares_gen = (x ** 2 for x in range(5))
print("gen expr:", list(squares_gen))
