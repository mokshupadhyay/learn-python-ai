"""Dataclasses — less boilerplate for data objects. Run: python3 05_dataclasses.py"""

from dataclasses import dataclass, field
from typing import List

@dataclass
class User:
    id: int
    name: str
    email: str
    tags: List[str] = field(default_factory=list)

u1 = User(1, "Alice", "alice@example.com", tags=["admin"])
u2 = User(2, "Bob", "bob@example.com")

print(u1)
print(u2)
print("same name?", u1 == User(1, "Alice", "alice@example.com", tags=["admin"]))

# Auto-generated __init__, __repr__, __eq__
