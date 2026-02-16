from playwright.sync_api import Playwright


class BookService:

    def __init__(self, playwright: Playwright, test_data):
        self.base_path = "/api/v1/Books"
        self.api_request_context = playwright.request.new_context(
            base_url=test_data["base_url"],
            extra_http_headers={"Content-Type": "application/json"}
        )

    def get_all_books(self):
        return self.api_request_context.get(self.base_path)

    def get_book_by_id(self, book_id: int):
        return self.api_request_context.get(f"{self.base_path}/{book_id}")

    def create_book(self, book: dict | None = None):
        return self.api_request_context.post(
            self.base_path,
            data=book or {}
        )

    def update_book(self, book_id: int, book: dict | None = None):
        return self.api_request_context.put(
            f"{self.base_path}/{book_id}",
            data=book or {}
        )

    def delete_book(self, book_id: int):
        return self.api_request_context.delete(
            f"{self.base_path}/{book_id}"
        )
