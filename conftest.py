import json
import os
import pytest
from playwright.sync_api import sync_playwright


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
        data = json.load(file)

    return data


@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p
