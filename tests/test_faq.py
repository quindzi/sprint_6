import allure
import pytest

from pages.main_page import MainPage


@allure.feature("FAQ — «Вопросы о важном»")
class TestFaqAccordion:

    @allure.title("FAQ: клик по вопросу №{index} открывает соответствующий ответ")
    @pytest.mark.parametrize("index", range(8), ids=[f"question_{i}" for i in range(8)])
    def test_faq_answer_opens(self, driver, index):
        main = MainPage(driver)
        main.open_main()
        main.accept_cookies()

        main.click_faq_question(index)
        answer_text = main.get_faq_answer_text(index)

        assert answer_text, f"Ответ на вопрос №{index} пустой или не открылся"