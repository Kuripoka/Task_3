from pages.base_page import BasePage
from locators.personal_account_locators import PersonalAccountLocators
import allure


class PersonalAccountPage(BasePage):
    @allure.step("Нажатие на ссылку \"История заказов\"")
    def click_order_history_link(self):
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
        return self.get_elements_texts(PersonalAccountLocators.ORDER_CARD_NUMBER)