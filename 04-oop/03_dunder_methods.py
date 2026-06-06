"""Dunder (magic) methods. Run: python3 03_dunder_methods.py"""

class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __str__(self):
        return f'"{self.title}" ({self.pages} pages)'

    def __repr__(self):
        return f"Book({self.title!r}, {self.pages})"

    def __len__(self):
        return self.pages

    def __eq__(self, other):
        if not isinstance(other, Book):
            return NotImplemented
        return self.title == other.title and self.pages == other.pages

b = Book("Learn Python", 350)
print("str:", str(b))
print("repr:", repr(b))
print("len:", len(b))
print("equal?", b == Book("Learn Python", 350))
