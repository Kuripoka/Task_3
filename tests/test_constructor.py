import pytest
from pages.constructor_page import ConstructorPage
from data import CONSTRUCTOR_NAVIGATION_ACTIONS
import allure


@allure.feature("Конструктор")
@pytest.mark.usefixtures("authorize_one_time_user")
class TestConstructor:
    @allure.title("Проверка навигации между лентой заказов и конструктором после авторизации")
    @pytest.mark.parametrize("click_method_name, check_method_name, test_id", CONSTRUCTOR_NAVIGATION_ACTIONS, ids=[t[2] for t in CONSTRUCTOR_NAVIGATION_ACTIONS])
    def test_order_list_navigation(self, driver, click_method_name, check_method_name, test_id):
        constructor_page = ConstructorPage(driver)
        getattr(constructor_page, click_method_name)()
        assert getattr(constructor_page, check_method_name)()

    @allure.title("Открытие модального окна ингредиента")
    def test_open_ingredient_modal_window(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.click_ingredient()
        assert constructor_page.is_ingredient_details_title_visible()

    @allure.title("Закрытие модального окна ингредиента")
    def test_close_ingredient_modal_window(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.click_close_ingredient_modal()
        assert constructor_page.is_constructor_title_visible() and constructor_page.is_ingredient_details_title_not_visible()

    @allure.title("Добавление ингредиента в заказ перетаскиванием")
    def test_add_ingredient(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.drag_ingredient_to_constructor()
        assert constructor_page.get_ingredient_counter() > 0

    @allure.title("Создание заказа")
    def test_order_creation(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.click_order_button()
        order_number = constructor_page.get_order_number()
        assert order_number and order_number != '9999'