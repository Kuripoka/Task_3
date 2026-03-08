from pages.base_page import BasePage
from locators.common_locators import CommonLocators
from locators.personal_account_locators import PersonalAccountLocators
import allure


class PersonalAccountPage(BasePage):
    @allure.step("Нажатие на ссылку \"История заказов\"")
    def click_order_history_link(self):
        if self.get_browser_name() == 'firefox':
            self.wait_for_element_to_disappear(CommonLocators.MODAL_OVERLAY)
        self.wait_and_click(PersonalAccountLocators.ORDER_HISTORY_LINK)

    @allure.step("Проверка видимости кнопки \"Выход\"")
    def is_logout_button_visible(self):
        try:
            element = self.wait_and_find_element(PersonalAccountLocators.LOGOUT_BUTTON)
            return element.is_displayed()
        except:
            return False

    @allure.step("Получение списка номеров заказов из истории")
    def get_order_history_numbers(self):
        self.wait_and_find_element(PersonalAccountLocators.ORDER_CARD_NUMBER)
        elements = self.driver.find_elements(*PersonalAccountLocators.ORDER_CARD_NUMBER)
        return [element.text for element in elements]