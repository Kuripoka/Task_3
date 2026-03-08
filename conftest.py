import pytest
from selenium import webdriver
from urls import urls
from pages.constructor_page import ConstructorPage
from pages.authorization_page import AuthorizationPage
from apis.api_preconditions import register_and_delete_user
from pages.order_list_page import OrderListPage

@pytest.fixture(params=['Chrome', 'Firefox'], scope='module')
def driver(request):
    if request.param == 'Chrome':
        browser_name = 'Chrome'
        driver = webdriver.Chrome()
    else:
        browser_name = 'Firefox'
        driver = webdriver.Firefox()
    driver.maximize_window()
    driver.get(urls.BASE_URL)
    yield driver
    driver.quit()

@pytest.fixture(scope='class')
def authorize_one_time_user(driver, register_and_delete_user):
    auth_data = register_and_delete_user
    driver.get(urls.BASE_URL)
    constructor_page = ConstructorPage(driver)
    constructor_page.click_personal_account_button()
    auth_page = AuthorizationPage(driver)
    auth_page.fill_email(auth_data['email'])
    auth_page.fill_password(auth_data['password'])
    auth_page.click_login_button()

@pytest.fixture(scope='class')
def authorize_static_user(driver):
    from data import STATIC_USER
    driver.get(urls.BASE_URL)
    constructor_page = ConstructorPage(driver)
    constructor_page.click_personal_account_button()
    auth_page = AuthorizationPage(driver)
    auth_page.login(STATIC_USER["EMAIL"], STATIC_USER["PASSWORD"])

@pytest.fixture(scope='class')
def create_order(driver, authorize_one_time_user):
    from tests.test_order_list import TestOrderList
    order_list_page = OrderListPage(driver)
    constructor_page = ConstructorPage(driver)
    order_list_page.click_order_list_button()
    TestOrderList.counter_all_time_before = order_list_page.get_completed_all_time_counter()
    TestOrderList.counter_today_before = order_list_page.get_completed_today_counter()
    constructor_page.click_constructor_button()
    constructor_page.drag_ingredient_to_constructor()
    constructor_page.click_order_button()
    TestOrderList.order_number = constructor_page.get_order_number()
    constructor_page.click_close_order_modal()
    order_list_page.click_order_list_button()
    TestOrderList.counter_all_time_after = order_list_page.get_completed_all_time_counter()
    TestOrderList.counter_today_after = order_list_page.get_completed_today_counter()