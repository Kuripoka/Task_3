from locators.authorization_locators import AuthorizationLocators
from locators.common_locators import CommonLocators
from pages.base_page import BasePage
import allure


class AuthorizationPage(BasePage):
    @allure.step("Клик по ссылке \"Восстановить пароль\"")
    def click_forgot_password_link(self):
        self.wait_and_click(AuthorizationLocators.FORGOT_PASSWORD_LINK)

    @allure.step("Заполнение email адреса")
    def fill_email(self, email: str):
        self.wait_and_send_keys(AuthorizationLocators.EMAIL_INPUT, email)

    @allure.step("Заполнение пароля")
    def fill_password(self, password: str):
        self.wait_and_send_keys(AuthorizationLocators.PASSWORD_INPUT, password)

    @allure.step("Клик по кнопке \"Войти\"")
    def click_login_button(self):
        if self.get_browser_name() == 'firefox':
            self.wait_for_element_to_disappear(CommonLocators.MODAL_OVERLAY)
        self.wait_and_click(AuthorizationLocators.LOGIN_BUTTON)
        self.wait_url_not_contains("/login")

    @allure.step("Авторизация пользователя")
    def login(self, email: str, password: str):
        self.fill_email(email)
        self.fill_password(password)
        self.click_login_button()