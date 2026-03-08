from locators.password_recovery_locators import PasswordRecoveryLocators
from locators.common_locators import CommonLocators
from pages.base_page import BasePage
import allure


class PasswordRecoveryPage(BasePage):
    @allure.step("Заполнение email адреса")
    def fill_email(self, email: str):
        self.wait_and_send_keys(PasswordRecoveryLocators.EMAIL_INPUT, email)
    
    @allure.step("Клик по кнопке \"Восстановить\"")
    def click_recovery_button(self):
        if self.get_browser_name() == 'firefox':
            self.wait_for_element_to_disappear(CommonLocators.MODAL_OVERLAY)
            self.click_with_js(PasswordRecoveryLocators.RECOVERY_BUTTON)
        else:
            self.wait_and_click(PasswordRecoveryLocators.RECOVERY_BUTTON)
    
    @allure.step("Проверка видимости кнопки \"Восстановить\"")
    def is_recovery_button_visible(self):
        try:
            self.wait_and_find_element(PasswordRecoveryLocators.RECOVERY_BUTTON)
            return True
        except Exception:
            return False

    @allure.step("Клик по иконке показать/скрыть пароль")
    def click_password_eye_icon(self):
        if self.get_browser_name() == 'firefox':
            self.wait_for_element_to_disappear(CommonLocators.MODAL_OVERLAY)
            self.click_with_js(PasswordRecoveryLocators.PASSWORD_EYE_ICON)
        else:
            self.wait_and_click(PasswordRecoveryLocators.PASSWORD_EYE_ICON)
    
    @allure.step("Проверка подсветки поля пароля")
    def is_password_field_highlighted(self):
        try:
            self.wait_and_find_element(PasswordRecoveryLocators.PASSWORD_INPUT_CONTAINER_ACTIVE)
            return True
        except Exception:
            return False
    
    @allure.step("Проверка видимости поля пароля")
    def is_password_input_visible(self):
        try:
            self.wait_and_find_element(PasswordRecoveryLocators.PASSWORD_INPUT)
            return True
        except Exception:
            return False