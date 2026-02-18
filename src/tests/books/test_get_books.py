from src.features.models.bookModel import Book, BookList
from src.features.services.booksServices import BookService


INVALID_BOOK_ID = 10_000_000_000
NOT_FOUND_BOOK_ID = 0
VALID_BOOK_ID = 1
STRING_BOOK_ID = "string"

'''
──────────────────────────────────────────────
Positive Scenarios - Response 200
──────────────────────────────────────────────
'''

def test_get_all_books(book_service):
    response = book_service.get_all_books()
    assert response.status == 200, f"Expected 200 but got {response.status}"
    books_json = response.json()

    # Schema validation (Pydantic)
    books = [Book.model_validate(b) for b in books_json]

    # Business assertions
    assert len(books) > 0
    assert len(books) == 200

    ids = [book.id for book in books]
    assert len(ids) == len(set(ids))


def test_get_single_book_with_valid_book_id(book_service):
    response = book_service.get_book_by_id(VALID_BOOK_ID)
    assert response.status == 200, f"Expected 200 but got {response.status}"

    # Schema validation
    book = Book.model_validate(response.json())

    # Business validation
    assert book.id == VALID_BOOK_ID
    assert book.title == "Book 1"
    assert book.pageCount == 100

'''
──────────────────────────────────────────────
Negative Scenarios - Response 404
──────────────────────────────────────────────
'''

def test_get_single_book_with_book_id_not_found(book_service):
    response = book_service.get_book_by_id(NOT_FOUND_BOOK_ID)
    assert response.status == 404 , f"Expected 404 but got {response.status}"

    book = response.json()

    assert book["type"] == "https://tools.ietf.org/html/rfc7231#section-6.5.4"
    assert book['title'] == "Not Found"
    assert book['status'] == 404

'''
──────────────────────────────────────────────
Negative Scenarios - Response 400
──────────────────────────────────────────────
'''
def test_get_single_book_with_book_id_invalid(book_service):
    response = book_service.get_book_by_id(INVALID_BOOK_ID)
    assert response.status == 400 , f"Expected 400 but got {response.status}"

    book = response.json()

    assert book["type"] == "https://tools.ietf.org/html/rfc7231#section-6.5.1"
    assert book['title'] == "One or more validation errors occurred."
    assert book['status'] == 400

    errors = book.get("errors", {})
    assert isinstance(errors, dict)

    id_errors = errors.get("id")
    assert isinstance(id_errors, list)
    assert len(id_errors) == 1

    msg = id_errors[0]
    assert isinstance(msg, str)
    assert "not valid" in msg.lower()
    assert str(10000000000) in msg

def test_get_single_book_with_book_id_string(book_service):
    response = book_service.get_book_by_id(STRING_BOOK_ID)
    assert response.status == 400 , f"Expected 400 but got {response.status}"

    book = response.json()

    assert book["type"] == "https://tools.ietf.org/html/rfc7231#section-6.5.1"
    assert book['title'] == "One or more validation errors occurred."
    assert book['status'] == 400

    errors = book.get("errors", {})
    assert isinstance(errors, dict)

    id_errors = errors.get("id")
    assert isinstance(id_errors, list)
    assert len(id_errors) == 1

    msg = id_errors[0]
    assert isinstance(msg, str)
    assert "not valid" in msg.lower()
    assert str(STRING_BOOK_ID) in msg
