from playwright.sync_api import Playwright

from src.features.models.bookModel import Book


class BookService:

    def __init__(self, api_context):
        self.base_path = "/api/v1/Books"
        self.api_request_context = api_context

    def get_all_books(self):
        return self.api_request_context.get(self.base_path)

    def get_book_by_id(self, book_id: int):
        return self.api_request_context.get(f"{self.base_path}/{book_id}")

    def create_book(self, book: Book):
        return self.api_request_context.post(
            self.base_path,
            data=book.model_dump()
        )

    def update_book(self, book_id: int, book: Book):
        return self.api_request_context.put(
            f"{self.base_path}/{book_id}",
            data=book.model_dump()
        )

    def delete_book(self, book_id: int):
        return self.api_request_context.delete(
            f"{self.base_path}/{book_id}"
        )
