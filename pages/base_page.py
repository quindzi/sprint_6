import allure
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    TIMEOUT = 10
    CLICK_RETRIES = 3

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.TIMEOUT)

    @allure.step("Открываем страницу {url}")
    def open(self, url):
        self.driver.get(url)

    def wait_for_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def _scroll_to_element(self, element):
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});", element
        )

    @allure.step("Скроллим до элемента {locator}")
    def scroll_to(self, locator):
        element = self.wait_for_visible(locator)
        self._scroll_to_element(element)
        return element

    @allure.step("Клик по элементу {locator}")
    def click(self, locator):
        element = self.wait_for_clickable(locator)
        for _ in range(self.CLICK_RETRIES):
            try:
                element.click()
                return
            except ElementClickInterceptedException:
                self._scroll_to_element(element)
                element = self.wait_for_clickable(locator)

    @allure.step("Заполняем поле {locator} значением «{text}»")
    def fill(self, locator, text):
        element = self.wait_for_visible(locator)
        element.clear()
        element.send_keys(text)

