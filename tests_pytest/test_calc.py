from playwright.sync_api import Page, expect

def test_calorie_calculator_basic(page: Page):
    # 1. Открываем сайт
    page.goto("https://all-practice.netlify.app/tasks/calorie_calculator/calorie_calculator")
    
    # --- СТАВИМ ПАУЗУ ЗДЕСЬ ---
    page.pause() 
    # После того как вы нажмете "Resume" в инспекторе, тест пойдет дальше

    # 2. Вводим вес
    page.locator("#weightInput").fill("70")

    # 3. Выбираем пол
    page.get_by_label("Женский").check()

    # 4. Выбираем цель (выпадающий список)
    page.locator("#goalSelect").select_option("weightGain")

    # 5. Нажимаем кнопку
    page.get_by_role("button", name="Рассчитать").click()
    
    # --- МОЖНО ПОСТАВИТЬ ПАУЗУ И ЗДЕСЬ, ЧТОБЫ УВИДЕТЬ РЕЗУЛЬТАТ ---
    page.pause()

    # 6. Проверяем результат
    expect(page.get_by_text("1800")).to_be_visible()