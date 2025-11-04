from playwright.sync_api import expect
from pages.base_page import BasePage
import allure


class LoginPage(BasePage):
    EMAIL_INPUT = "[name=login]"
    PASSWORD_INPUT = "[name=pass]"
    LOGIN_BUTTON = "button:has-text('Войти')"
    LOGOUT_BUTTON = "//button[text()='Выйти']"

    @allure.step("Авторизация: {email}")
    def login(self, email: str, password: str):
        self.navigate()
        # Ждём что поле email доступно для ввода (страница загружена)
        expect(self.page.locator(self.EMAIL_INPUT)).to_be_editable(timeout=60000)
        self.fill(self.EMAIL_INPUT, email)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
        self._wait_for_login_success()

    def _wait_for_login_success(self):
        """Приватный метод для ожидания успешного логина"""
        try:
            # Вместо wait_for_timeout ждем появления кнопки "Выйти"
            self.page.locator(self.LOGOUT_BUTTON).wait_for(state="visible", timeout=60000)
        except Exception as e:  # ← ДОБАВИТЬ обработку исключения
            self.screenshot("login_failed")
            raise Exception(f"Логин не удался: {e}")

    def is_logged_in(self) -> bool:
        return self.is_visible(self.LOGOUT_BUTTON)