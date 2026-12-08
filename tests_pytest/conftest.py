from playwright.sync_api import Page
import pytest

@pytest.fixture
def setup_main_page(page: Page):
    page.goto("https://vladislaveremeev.gitbook.io/qa_bible")

@pytest.fixture
def calc_main(page: Page):
    page.goto("https://all-practice.netlify.app/tasks/calorie_calculator/calorie_calculator")

@pytest.fixture
def litres_main(page: Page):
    page.goto("https://www.litres.ru/")