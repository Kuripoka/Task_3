from selenium.webdriver.common.by import By


class PersonalAccountLocators:
    ORDER_HISTORY_LINK = (By.XPATH, "//a[@href='/account/order-history']")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выход')]")
    ORDER_CARD_NUMBER = (By.XPATH, "//p[@class='text text_type_digits-default' and contains(text(), '#')]")