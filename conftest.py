import json
import os
import pytest
from playwright.sync_api import sync_playwright
from src.features.services.booksServices import BookService


# -----------------------------
# Test Data (session scope)
# -----------------------------
@pytest.fixture(scope="session")
def test_data():
    project_root = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(
        project_root,
        "src",
        "utils",
        "data",
        "data.json"
    )

    with open(data_path, "r") as file:
        return json.load(file)


# -----------------------------
# Playwright Instance
# -----------------------------
@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p


# -----------------------------
# API Context (function scope)
# -----------------------------
@pytest.fixture
def api_context(playwright_instance, test_data):
    context = playwright_instance.request.new_context(
        base_url=test_data["base_url"],
        extra_http_headers={"Content-Type": "application/json"}
    )
    yield context
    context.dispose()


# -----------------------------
# Book Service
# -----------------------------
@pytest.fixture
def book_service(api_context):
    return BookService(api_context)
