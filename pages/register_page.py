import allure
from playwright.sync_api import Page


class RegisterPage:
    def __init__(self, page: Page):
        self.page = page

        self._email_field = page.get_by_placeholder("Email")
        self._password_field = page.get_by_placeholder("Пароль")
        self._register_button = page.get_by_role("button", name="НЕ Зарегистрироваться")

    @allure.step("Ввести емаил: {email}")
    def enter_email(self, email: str):
        self._email_field.fill(email)

    @allure.step("Ввести емаил: {password}")
    def enter_password(self, password: str):
        self._password_field.fill(password)

    @allure.step("Нажать кнопку 'Зарегистрироваться'")
    def click_register_button(self):
        self._register_button.click()