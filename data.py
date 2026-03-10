from locators.personal_account_locators import PersonalAccountLocators
from locators.authorization_locators import AuthorizationLocators

class Config: 
    DEFAULT_TIMEOUT = 2

browser_name = None

STATIC_USER = {
    "EMAIL": "kurismoke@yandex.ru",
    "PASSWORD": "qaz123wsx"
}

CONSTRUCTOR_NAVIGATION_ACTIONS = [
    ("click_order_list_button", "is_order_list_title_visible", "ORDER_LIST"),
    ("click_constructor_button", "is_constructor_title_visible", "CONSTRUCTOR"),
]

ORDERS_DATA = {
    "counter_all_time_before": 0,
    "counter_all_time_after": 0,
    "counter_today_before": 0,
    "counter_today_after": 0,
    "order_number": None,
}

PERSONAL_ACCOUNT_LINKS = [
    (PersonalAccountLocators.ORDER_HISTORY_LINK, PersonalAccountLocators.ORDER_CARD_NUMBER, "ORDER_HISTORY"),
    (PersonalAccountLocators.LOGOUT_BUTTON, AuthorizationLocators.LOGIN_BUTTON, "LOGOUT"),
]