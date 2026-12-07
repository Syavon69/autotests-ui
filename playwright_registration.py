from playwright.sync_api import sync_playwright, expect

with sync_playwright() as playwright:
    # Открываем браузер и создаем новую страницу
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()

    # Переходим на страницу регистрации
    page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration")

    # Проверяем отображение поля Email
    email_input = page.get_by_test_id("registration-form-email-input").locator("input")
    expect(email_input).to_be_visible()

    # Заполняем поле Email
    email_input.fill("user.name@gmail.com")

    # Проверяем отображение поля Username
    username_input = page.get_by_test_id("registration-form-username-input").locator("input")
    expect(username_input).to_be_visible()

    # Заполняем поле Username
    username_input.fill("username")

    # Проверяем отображение поля Password
    password_input = page.get_by_test_id("registration-form-password-input").locator("input")
    expect(password_input).to_be_visible()

    # Заполняем поле Password
    password_input.fill("password")

    # Проверяем отображение кнопки Registration
    registration_button = page.get_by_test_id("registration-page-registration-button")
    expect(registration_button).to_be_visible()

    # Кликаем кнопку Registration
    registration_button.click()

    # Проверяем, что на странице "Dashboard" отображается заголовок "Dashboard"
    dashboard_toolbar_title = page.get_by_test_id("dashboard-toolbar-title-text")
    expect(dashboard_toolbar_title).to_be_visible()
    expect(dashboard_toolbar_title).to_have_text("Dashboard")
