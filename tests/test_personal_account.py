import pytest
from pages.constructor_page import ConstructorPage
from pages.personal_account_page import PersonalAccountPage
from pages.base_page import BasePage
from locators.common_locators import CommonLocators
from locators.personal_account_locators import PersonalAccountLocators
from data import PERSONAL_ACCOUNT_LINKS
import allure


@allure.suite("Личный кабинет")
@pytest.mark.usefixtures("authorize_static_user")
class TestPersonalAccountNavigation:
    @allure.title("Навигация по кнопке \"Личный кабинет\"")
    def test_personal_account_navigation(self, driver):
        constructor_page = ConstructorPage(driver)
        base_page = BasePage(driver)
        constructor_page.click_personal_account_button()
        base_page.wait_url_contains("/account")
        personal_account_page = PersonalAccountPage(driver)
        personal_account_page.wait_and_find_element(PersonalAccountLocators.LOGOUT_BUTTON)
        assert personal_account_page.is_logout_button_visible()

    @allure.title("Проверка функциональности ссылок в личном кабинете")
    @pytest.mark.parametrize("click_locator, expected_locator, test_id", PERSONAL_ACCOUNT_LINKS, ids=[t[2] for t in PERSONAL_ACCOUNT_LINKS])
    def test_personal_account_links_usage(self, driver, click_locator, expected_locator, test_id):
        base_page = BasePage(driver)
        personal_account_page = PersonalAccountPage(driver)
        personal_account_page.wait_and_find_element(PersonalAccountLocators.LOGOUT_BUTTON)
        base_page.wait_for_element_to_disappear(CommonLocators.MODAL_OVERLAY)
        base_page.wait_and_click(click_locator)
        element = base_page.wait_and_find_element(expected_locator)
        assert element.is_displayed()