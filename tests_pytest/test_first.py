from playwright.sync_api import Page, expect

def test_main_page_title(page: Page):
    page.goto("https://vladislaveremeev.gitbook.io/qa_bible")
    assert page.title() == "Введение | QA_Bible"

def test_stlc_sdlc_title(page: Page):
    page.goto("https://vladislaveremeev.gitbook.io/qa_bible")
    page.locator("xpath=//*[@id=\"_R_55pisdmiv5ubsnpfivb_\"]").click()
    expect(page).to_have_title("SDLC и STLC | QA_Bible")