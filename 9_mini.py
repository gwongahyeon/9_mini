class Book:
    def __init__(self, title, author, pages):
        if not isinstance(pages, int) or pages <= 0:
            raise ValueError("pages must be a positive integer")

        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return f"'{self.title}' by {self.author} ({self.pages}p)"

    def __eq__(self, other):
        return self.title == other.title and self.author == other.author

    def __lt__(self, other):
        return self.pages < other.pages


print("--- Part 1 ---")

book1 = Book("Python Crash Course", "Eric Matthes", 544)
book2 = Book("Clean Code", "Robert Martin", 431)
book3 = Book("The Pragmatic Programmer", "David Thomas", 352)
book4 = Book("Fluent Python", "Luciano Ramalho", 792)

print(book1)
print(book2)
print(book3)
print(book4)

try:
    invalid_book = Book("Invalid Book", "Unknown", -50)
except ValueError as e:
    print(f"ValueError: {e}")


print("\n--- Part 2 ---")

book_a = Book("Clean Code", "Robert Martin", 431)
book_b = Book("Clean Code", "Robert Martin", 100)

print(f"book_a == book_b: {book_a == book_b}")

books = [book1, book2, book3, book4]

sorted_books = sorted(books)

print("--- Sorted by pages ---")
for book in sorted_books:
    print(book)
