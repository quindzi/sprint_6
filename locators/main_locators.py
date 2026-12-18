from selenium.webdriver.common.by import By

MAIN_URL = "https://qa-scooter.praktikum-services.ru/"

class MainPageLocators:
    COOKIE_ACCEPT = (By.XPATH, "//button[contains(., 'да всё привыкли')]")

    ORDER_BUTTON_TOP = (By.XPATH, "(//button[text()='Заказать'])[1]")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "(//button[text()='Заказать'])[last()]")

    SAMOKAT_LOGO = (By.CLASS_NAME, "Header_LogoScooter__3lsAR")
    YANDEX_LOGO = (By.CLASS_NAME, "Header_LogoYandex__3TSOI")

    FAQ_QUESTION = "accordion__heading-{}"
    FAQ_ANSWER = "accordion__panel-{}"
    