"""Shallow vs deep copy, mutability. Run: python3 03_copy_and_mutability.py"""

import copy

# Immutable: int, str, tuple — cannot change in place
s = "hello"
# s[0] = "H"  # would raise TypeError

# Mutable: list, dict, set — change in place
original = [1, 2, [3, 4]]
alias = original              # same object — NOT a copy
shallow = original.copy()     # new outer list, inner list shared
deep = copy.deepcopy(original)

original[0] = 99
original[2].append(5)

print("original:", original)
print("alias (same ref):", alias)
print("shallow (inner shared):", shallow)
print("deep (fully independent):", deep)

# Tuple with mutable inside — tuple is immutable but inner list can change
t = (1, [2, 3])
t[1].append(4)
print("\ntuple with mutable inside:", t)
