from src.features.services.booksServices import BookService
from src.features.validators.bookValidator import validate_book_list

def test_get_all_books(playwright_instance, test_data):
    bookService = BookService(playwright_instance, test_data)
    response = bookService.get_all_books()
    assert response.status == 200
    validate_book_list(response.json())
