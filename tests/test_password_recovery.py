from pages.constructor_page import ConstructorPage
from pages.authorization_page import AuthorizationPage
from pages.password_recovery_page import PasswordRecoveryPage
from data import STATIC_USER
import allure


@allure.feature("Восстановление пароля")
class TestPasswordRecovery:
    @allure.title("Проверка перехода по кнопке \"Восстановить пароль\"")
    def test_navigate_to_password_recovery_page(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.click_personal_account_button()
        auth_page = AuthorizationPage(driver)
        auth_page.click_forgot_password_link()
        recovery_page = PasswordRecoveryPage(driver)
        assert recovery_page.is_recovery_button_visible()

    @allure.title("Проверка ввода email и клика по кнопке \"Восстановить\"")
    def test_enter_email_and_click_recovery_button(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.click_personal_account_button()
        auth_page = AuthorizationPage(driver)
        auth_page.click_forgot_password_link()
        recovery_page = PasswordRecoveryPage(driver)
        recovery_page.fill_email(STATIC_USER["EMAIL"])
        recovery_page.click_recovery_button()
        assert recovery_page.is_password_input_visible()

    @allure.title("Проверка фокуса и подсветки поля пароля при клике по иконке глаза")
    def test_password_field_highlight_on_eye_icon_click(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.click_personal_account_button()
        auth_page = AuthorizationPage(driver)
        auth_page.click_forgot_password_link()
        recovery_page = PasswordRecoveryPage(driver)
        recovery_page.fill_email(STATIC_USER["EMAIL"])
        recovery_page.click_recovery_button()
        recovery_page.click_password_eye_icon()
        assert recovery_page.is_password_field_highlighted()