import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from locators.main_locators import MAIN_URL, MainPageLocators as Loc
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step("Открываем главную страницу «Самоката»")
    def open_main(self):
        self.open(MAIN_URL)

    @allure.step("Принимаем куки")
    def accept_cookies(self):
        try:
            self.click(Loc.COOKIE_ACCEPT)
        except Exception:
            pass

    @allure.step("Нажимаем кнопку «Заказать» ({entry_point})")
    def click_order_button(self, entry_point: str):
        locator = Loc.ORDER_BUTTON_TOP if entry_point == "top" else Loc.ORDER_BUTTON_BOTTOM
        self.scroll_to(locator)
        self.click(locator)

    @allure.step("Раскрываем вопрос №{index} в «Вопросах о важном»")
    def click_faq_question(self, index: int):
        locator = (By.ID, Loc.FAQ_QUESTION.format(index))
        self.scroll_to(locator)
        self.click(locator)

    @allure.step("Читаем текст открытого ответа №{index}")
    def get_faq_answer_text(self, index: int) -> str:
        locator = (By.ID, Loc.FAQ_ANSWER.format(index))
        answer = self.wait.until(EC.visibility_of_element_located(locator))
        return answer.text.strip()

    @allure.step("Нажимаем логотип «Самоката»")
    def click_samokat_logo(self):
        self.click(Loc.SAMOKAT_LOGO)

    @allure.step("Нажимаем логотип Яндекса")
    def click_yandex_logo(self):
        self.click(Loc.YANDEX_LOGO)

    @allure.step("Проверяем, что мы на главной странице")
    def is_on_main_page(self) -> bool:
        return self.wait.until(EC.url_to_be(MAIN_URL))
    