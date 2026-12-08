from playwright.sync_api import Page
import pytest

@pytest.fixture(autouse=True)
def setup_main_page(page: Page):
    page.goto("https://vladislaveremeev.gitbook.io/qa_bible")
