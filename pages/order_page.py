import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators.order_locators import OrderPageLocators as Loc
from pages.base_page import BasePage


class OrderPage(BasePage):

    @allure.step("Заполняем первый шаг формы: {data}")
    def fill_first_form(self, data: dict):
        self.fill(Loc.NAME_INPUT, data["name"])
        self.fill(Loc.SURNAME_INPUT, data["surname"])
        self.fill(Loc.ADDRESS_INPUT, data["address"])
        self.fill(Loc.METRO_INPUT, data["metro"])
        self.select_metro(data["metro"])
        self.fill(Loc.PHONE_INPUT, data["phone"])
        self.click(Loc.NEXT_BUTTON)

    @allure.step("Выбираем станцию метро «{metro}» из подсказок")
    def select_metro(self, metro: str):
        option = (By.XPATH, Loc.METRO_OPTION.format(metro))
        short_wait = WebDriverWait(self.driver, 5)
        field = self.driver.find_element(*Loc.METRO_INPUT)

        for attempt in range(4):
            if attempt > 0:
                # Escape закрывает список, повторный ввод запускает фильтр заново
                field.send_keys(Keys.ESCAPE)
                field.clear()
                field.send_keys(metro)
            try:
                short_wait.until(EC.visibility_of_element_located(option))
                self.click(option)
                return
            except TimeoutException:
                continue

        dropdown = self.driver.find_element(
            By.XPATH, "//div[contains(@class,'select-search__select')]"
        )
        raise TimeoutException(
            f"Станция «{metro}» не появилась в подсказках за 4 попытки. "
            f"HTML списка: {dropdown.get_attribute('innerHTML')[:2000]}"
        )

    @allure.step("Заполняем второй шаг формы: {data}")
    def fill_second_form(self, data: dict):
        date_field = self.wait_for_clickable(Loc.DATE_INPUT)
        date_field.send_keys(data["date"])
        date_field.send_keys(Keys.ENTER)

        self.click(Loc.RENTAL_PERIOD_DROPDOWN)
        option = (By.XPATH, Loc.RENTAL_OPTION.format(data["period"]))
        self.click(option)

        for color in data["colors"]:
            self.click((By.ID, color))

        self.fill(Loc.COMMENT_INPUT, data["comment"])
        self.scroll_to(Loc.ORDER_SUBMIT_BUTTON)
        self.click(Loc.ORDER_SUBMIT_BUTTON)

    @allure.step("Подтверждаем заказ кнопкой «Да»")
    def confirm_order(self):
        self.click(Loc.CONFIRM_YES_BUTTON)

    @allure.step("Проверяем, что открылось окно «Заказ оформлен»")
    def is_success_shown(self) -> bool:
        return self.wait_for_visible(Loc.SUCCESS_HEADER).is_displayed()
    