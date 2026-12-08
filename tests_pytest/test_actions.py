from playwright.sync_api import Page, expect

def test_litres(page: Page, litres_main):
    search_input = page.get_by_test_id("search__input")
    search_input.fill("python")
    expect(search_input).to_be_visible()  # проверка на локаторе, а не на результате fill()
    page.keyboard.press("Enter")
    
    expect(page).to_have_url("https://www.litres.ru/search/?q=python")
    page.locator("xpath=//*[@aria-description='Книги, которые можно читать без ограничений с активной Литрес: Подпиской']").click(delay=300)

    page.wait_for_timeout(2000) 
    page.locator("//*[@id='languages-ru']").check(force=True)

    page.locator("button:has-text('Принять')").click()
    page.pause()