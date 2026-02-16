import re
from src.features.models.bookModel import Book


def validate_book(book: Book) -> None:
    assert book is not None, "Book is None"
    assert isinstance(book, dict), "Book is not a dictionary"

    assert isinstance(book.get("id"), int), "id must be int"

    title = book.get("title")
    assert title is None or isinstance(title, str)

    description = book.get("description")
    assert description is None or isinstance(description, str)

    assert isinstance(book.get("pageCount"), int)

    excerpt = book.get("excerpt")
    assert excerpt is None or isinstance(excerpt, str)

    publish_date = book.get("publishDate")
    assert isinstance(publish_date, str)
    assert re.match(r"^\d{4}-\d{2}-\d{2}T", publish_date)


def validate_book_list(books: list[Book]) -> None:
    assert isinstance(books, list)
    assert len(books) == 200

    for index, book in enumerate(books):
        validate_book(book)
        assert book["id"] == index + 1
