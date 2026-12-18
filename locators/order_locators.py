from selenium.webdriver.common.by import By

class OrderPageLocators:

    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")

    METRO_INPUT = (By.XPATH, "//input[@class='select-search__input' and @placeholder='* Станция метро']")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

    DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD_DROPDOWN = (By.CLASS_NAME, "Dropdown-root")
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_SUBMIT_BUTTON = (By.XPATH, "//div[contains(@class,'Order_Buttons')]/button[2]")

    CONFIRM_YES_BUTTON = (By.XPATH, "//button[text()='Да']")
    SUCCESS_HEADER = (By.CLASS_NAME, "Order_ModalHeader__3FDaJ")

    METRO_DROPDOWN = (By.XPATH, "//div[contains(@class,'select-search__select')]")
    METRO_OPTION = ("//div[contains(@class,'select-search__select')]""//*[contains(@class,'select-search__option') and contains(.,'{}')]")
    RENTAL_OPTION = "//div[contains(@class,'Dropdown-option') and text()='{}']"