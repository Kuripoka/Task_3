from pages.base_page import BasePage
from locators.common_locators import CommonLocators
from locators.order_list_locators import OrderListLocators
from selenium.webdriver.support import expected_conditions as EC
import allure


class OrderListPage(BasePage):
    @allure.step("Клик по кнопке \"Лента Заказов\"")
    def click_order_list_button(self):
        if self.get_browser_name() == 'firefox':
            self.wait_for_element_to_disappear(CommonLocators.MODAL_OVERLAY)
        self.wait_and_click(CommonLocators.ORDER_LIST_BUTTON)

    @allure.step("Получение значения счётчика \"Выполнено за все время\"")
    def get_completed_all_time_counter(self):
        element = self.wait_and_find_element(OrderListLocators.COMPLETED_ALL_TIME_COUNTER)
        return int(element.text)

    @allure.step("Получение значения счётчика \"Выполнено за сегодня\"")
    def get_completed_today_counter(self):
        element = self.wait_and_find_element(OrderListLocators.COMPLETED_TODAY_COUNTER)
        return int(element.text)

    @allure.step("Клик по первой карточке заказа в ленте")
    def click_first_order_card(self):
        if self.get_browser_name() == 'firefox':
            self.wait_for_element_to_disappear(CommonLocators.MODAL_OVERLAY)
        self.wait_and_click(OrderListLocators.ORDER_CARD)

    @allure.step("Проверка наличия заголовка \"Состав\" в модальном окне заказа")
    def is_order_details_composition_visible(self):
        return self.wait_and_find_element(OrderListLocators.ORDER_DETAILS_COMPOSITION_HEADER)

    @allure.step("Получение списка номеров заказов \"В работе\"")
    def get_in_progress_orders(self):
        self.wait.until(EC.visibility_of_element_located(OrderListLocators.IN_PROGRESS_ORDER_NUMBER))
        elements = self.driver.find_elements(*OrderListLocators.IN_PROGRESS_ORDER_NUMBER)
        return [element.text for element in elements]

    @allure.step("Получение списка номеров заказов из ленты")
    def get_order_feed_numbers(self):
        self.wait_and_find_element(OrderListLocators.ORDER_CARD_NUMBER)
        elements = self.driver.find_elements(*OrderListLocators.ORDER_CARD_NUMBER)
        return [element.text for element in elements]

    @allure.step("Клик по кнопке закрытия модального окна деталей заказа")
    def click_close_order_details_modal(self):
        self.wait_and_click(OrderListLocators.CLOSE_ORDER_DETAILS_MODAL_BUTTON)
