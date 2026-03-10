from selenium.webdriver.common.by import By

class PasswordRecoveryLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@type='text' and @name='name']")
    RECOVERY_BUTTON = (By.XPATH, "/html/body/div[1]/div/main/div/form/button")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Введите новый пароль']")
    PASSWORD_EYE_ICON = (By.XPATH, "//div[@class='input__icon input__icon-action']")
    PASSWORD_INPUT_CONTAINER_ACTIVE = (By.XPATH, "//input[@name='Введите новый пароль']/ancestor::div[contains(@class, 'input_status_active')]")