from playwright.sync_api import sync_playwright, expect

with sync_playwright() as playwright:
    # Открываем браузер и создаем новую страницу
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()

    # Переходим на страницу регистрации
    page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration")

    # Проверяем, что кнопка регистрации неактивна
    registration_button = page.get_by_test_id("registration-page-registration-button")
    expect(registration_button).to_be_disabled()

    # Заполняем с помощью клавиатуры поле Email
    email_input = page.get_by_test_id("registration-form-email-input").locator("input")
    email_input.focus()
    for character in 'user.name@gmail.com':
        page.keyboard.press(character, delay=100)

    # Заполняем с помощью клавиатуры поле Username
    username_input = page.get_by_test_id("registration-form-username-input").locator("input")
    username_input.focus()
    for character in 'username':
        page.keyboard.press(character, delay=100)

    # Заполняем с помощью клавиатуры поле Password
    password_input = page.get_by_test_id("registration-form-password-input").locator("input")
    password_input.focus()
    for character in 'password':
        page.keyboard.press(character, delay=100)

    # Проверяем, что кнопка регистрации активна
    registration_button = page.get_by_test_id("registration-page-registration-button")
    expect(registration_button).not_to_be_disabled()
