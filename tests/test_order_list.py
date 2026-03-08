import pytest
from pages.order_list_page import OrderListPage
from pages.constructor_page import ConstructorPage
from pages.personal_account_page import PersonalAccountPage
import allure


@allure.feature("Лента заказов")
@pytest.mark.usefixtures("create_order")
class TestOrderList:
    counter_all_time_before = 0
    counter_all_time_after = 0
    counter_today_before = 0
    counter_today_after = 0
    order_number = None

    @allure.title("При создании заказа счётчик увеличивается")
    @pytest.mark.parametrize("counter_key", ["counter_all_time", "counter_today"], ids=["ALL_TIME", "TODAY"])
    def test_order_increases_counters(self, driver, counter_key):
        assert getattr(TestOrderList, f"{counter_key}_after") == getattr(TestOrderList, f"{counter_key}_before") + 1

    @allure.title("После оформления заказа его номер появляется в разделе В работе")
    def test_order_appears_in_progress(self, driver):
        order_list_page = OrderListPage(driver)
        in_progress_orders = order_list_page.get_in_progress_orders()
        assert TestOrderList.order_number in [order.lstrip('0') for order in in_progress_orders]

    @allure.title("Клик по заказу открывает модальное окно с деталями")
    def test_open_order_details(self, driver):
        order_list_page = OrderListPage(driver)
        order_list_page.click_order_list_button()
        order_list_page.click_first_order_card()
        assert order_list_page.is_order_details_composition_visible()
        order_list_page.click_close_order_details_modal()

    @allure.title("Заказы из раздела 'История заказов' отображаются в 'Ленте заказов'")
    def test_order_from_history_appears_in_feed(self, driver):
        constructor_page = ConstructorPage(driver)
        personal_account_page = PersonalAccountPage(driver)
        order_list_page = OrderListPage(driver)
        constructor_page.click_personal_account_button()
        personal_account_page.click_order_history_link()
        history_numbers = personal_account_page.get_order_history_numbers()
        order_number = history_numbers[0]
        order_list_page.click_order_list_button()
        feed_numbers = order_list_page.get_order_feed_numbers()
        assert order_number in feed_numbers