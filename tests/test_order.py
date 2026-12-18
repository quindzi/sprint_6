import allure
import pytest
from selenium.webdriver.support import expected_conditions as EC

from data import ORDER_DATA_1, ORDER_DATA_2
from pages.main_page import MainPage
from pages.order_page import OrderPage


@allure.feature("Заказ самоката — позитивный сценарий")
class TestOrderFlow:

    @allure.title("Заказ оформляется через кнопку «Заказать» ({entry_point}), набор данных {order_data}")
    @pytest.mark.parametrize(
        "entry_point, order_data",
        [("top", ORDER_DATA_1), ("bottom", ORDER_DATA_2)],
        ids=["top_button_dataset_1", "bottom_button_dataset_2"],
    )
    def test_order_flow(self, driver, entry_point, order_data):
        main = MainPage(driver)
        main.open_main()
        main.accept_cookies()

        main.click_order_button(entry_point)

        order = OrderPage(driver)
        order.fill_first_form(order_data)
        order.fill_second_form(order_data)
        order.confirm_order()

        assert order.is_success_shown(), "Окно «Заказ оформлен» не появилось"

    @allure.title("Клик по логотипу «Самоката» возвращает на главную страницу")
    def test_samokat_logo_returns_to_main(self, driver):
        main = MainPage(driver)
        main.open_main()
        main.accept_cookies()
        main.click_order_button("top") 
        main.click_samokat_logo()
        assert main.is_on_main_page(), "Логотип «Самоката» не вернул на главную"

    @allure.title("Клик по логотипу Яндекса открывает Дзен в новом окне")
    def test_yandex_logo_opens_dzen(self, driver):
        main = MainPage(driver)
        main.open_main()
        main.accept_cookies()

        main.click_yandex_logo()

        main.wait.until(lambda d: len(d.window_handles) > 1)
        driver.switch_to.window(driver.window_handles[-1])
        main.wait.until(EC.url_contains("dzen.ru"))

        assert "dzen.ru" in driver.current_url, f"Открылась не Дзен-страница: {driver.current_url}"