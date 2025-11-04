from playwright.sync_api import Page
import allure

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = "https://dev.topklik.online/"

    def navigate(self):
        """Переход на базовый URL"""
        self.page.goto(self.base_url)
        self.page.wait_for_load_state("networkidle")  # ← Лучше чем domcontentloaded

    def click(self, selector: str):
        """Клик с ожиданием элемента"""
        self.page.locator(selector).wait_for()  # ← Ждем появления
        self.page.locator(selector).click()

    def fill(self, selector: str, text: str):
        """Заполнение поля"""
        self.page.locator(selector).wait_for()
        self.page.locator(selector).fill(text)

    def get_text(self, selector: str) -> str:
        """Получение текста элемента"""
        self.page.locator(selector).wait_for()
        return self.page.locator(selector).inner_text()

    def is_visible(self, selector: str, timeout: int = 5000) -> bool:
        """Проверка видимости элемента"""
        try:
            return self.page.locator(selector).is_visible(timeout=timeout)
        except:
            return False

    def screenshot(self, name: str):
        """Скриншот с прикреплением к Allure"""
        screenshot = self.page.screenshot(full_page=True)
        allure.attach(
            screenshot,
            name=name,
            attachment_type=allure.attachment_type.PNG
        )