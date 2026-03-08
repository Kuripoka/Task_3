from pages.base_page import BasePage
from locators.common_locators import CommonLocators
from locators.order_list_locators import OrderListLocators
from locators.constructor_locators import ConstructorLocators
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import allure


class ConstructorPage(BasePage):
    @allure.step("Клик по кнопке \"Личный кабинет\"")
    def click_personal_account_button(self):
        if self.get_browser_name() == 'firefox':
            self.wait_for_element_to_disappear(CommonLocators.MODAL_OVERLAY)
        self.wait_and_click(CommonLocators.PERSONAL_ACCOUNT_BUTTON)

    @allure.step("Клик по кнопке \"Лента Заказов\"")
    def click_order_list_button(self):
        if self.get_browser_name() == 'firefox':
            self.wait_for_element_to_disappear(CommonLocators.MODAL_OVERLAY)
        self.wait_and_click(CommonLocators.ORDER_LIST_BUTTON)

    @allure.step("Клик по кнопке \"Конструктор\"")
    def click_constructor_button(self):
        if self.get_browser_name() == 'firefox':
            self.wait_for_element_to_disappear(CommonLocators.MODAL_OVERLAY)
        self.wait_and_click(CommonLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Проверка наличия заголовка \"Лента заказов\"")
    def is_order_list_title_visible(self):
        return self.wait_and_find_element(OrderListLocators.ORDER_LIST_PAGE_TITLE)

    @allure.step("Проверка наличия заголовка \"Соберите бургер\"")
    def is_constructor_title_visible(self):
        return self.wait_and_find_element(ConstructorLocators.CONSTRUCTOR_PAGE_TITLE)

    @allure.step("Клик по ингредиенту \"Флюоресцентная булка R2-D3\"")
    def click_ingredient(self):
        if self.get_browser_name() == 'firefox':
            self.wait_for_element_to_disappear(CommonLocators.MODAL_OVERLAY)
        self.wait_and_click(ConstructorLocators.INGREDIENT_FLUORESCENT_BUN)

    @allure.step("Проверка наличия заголовка \"Детали ингредиента\"")
    def is_ingredient_details_title_visible(self):
        return self.wait_and_find_element(ConstructorLocators.INGREDIENT_DETAILS_TITLE)

    @allure.step("Проверка отсутствия заголовка \"Детали ингредиента\"")
    def is_ingredient_details_title_not_visible(self):
        self.wait_for_element_to_disappear(ConstructorLocators.INGREDIENT_DETAILS_TITLE)
        return True

    @allure.step("Клик по кнопке закрытия модального окна ингредиента")
    def click_close_ingredient_modal(self):
        self.wait_and_click(ConstructorLocators.CLOSE_INGREDIENT_MODAL_BUTTON)

    @allure.step("Перетаскивание ингредиента из ассортимента в заказ")
    def drag_ingredient_to_constructor(self):
        source = self.wait_and_find_element(ConstructorLocators.INGREDIENT_FLUORESCENT_BUN)
        target = self.wait_and_find_element(ConstructorLocators.BUN_PLACEHOLDER_TOP)
        self.drag_and_drop_element(source, target)

    @allure.step("Получение значения счётчика ингредиента")
    def get_ingredient_counter(self):
        element = self.wait_and_find_element(ConstructorLocators.INGREDIENT_COUNTER)
        return int(element.text)

    @allure.step("Клик по кнопке \"Оформить заказ\"")
    def click_order_button(self):
        self.wait_and_click(ConstructorLocators.ORDER_BUTTON)

    @allure.step("Ожидание и получение номера заказа")
    def get_order_number(self):
        self.wait.until(EC.visibility_of_element_located(ConstructorLocators.ORDER_NUMBER))
        WebDriverWait(self.driver, 30).until(
            EC.text_to_be_present_in_element(ConstructorLocators.ORDER_NUMBER, '9999')
        )
        WebDriverWait(self.driver, 30).until_not(
            EC.text_to_be_present_in_element(ConstructorLocators.ORDER_NUMBER, '9999')
        )
        return self.driver.find_element(*ConstructorLocators.ORDER_NUMBER).text

    @allure.step("Закрытие модального окна заказа")
    def click_close_order_modal(self):
        self.wait_and_click(ConstructorLocators.CLOSE_ORDER_MODAL_BUTTON)