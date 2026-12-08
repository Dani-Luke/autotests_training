from playwright.sync_api import Page, expect

def test_locator_role(page: Page):
    page.goto("https://vladislaveremeev.gitbook.io/qa_bible")
    page.get_by_role("link", name="Тест дизайн").click()
    expect(page).to_have_url("https://vladislaveremeev.gitbook.io/qa_bible/test-dizain")
    expect(page.locator("#gitbook-main-content").get_by_role("link", name="Dynamic - Black box")).to_be_visible()

def test_locators_role(page: Page):
    page.goto("https://vladislaveremeev.gitbook.io/qa_bible")
    page.get_by_role("link", name="Контакты").click()
    expect(page).to_have_url("https://vladislaveremeev.gitbook.io/qa_bible/kontakty")
    expect(page.get_by_text("Автор")).to_be_visible()

def test_locator_button(page: Page):
    page.goto("https://vladislaveremeev.gitbook.io/qa_bible")
    page.get_by_role("button", name="more").click()
    expect(page.get_by_text("Connect to VSCode")).to_be_visible()