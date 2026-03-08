from selenium.webdriver.common.by import By

class OrderListLocators:
    ORDER_LIST_PAGE_TITLE = (By.XPATH, "//h1[text()='Лента заказов']")
    COMPLETED_ALL_TIME_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p[contains(@class, 'OrderFeed_number')]")
    COMPLETED_TODAY_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p[contains(@class, 'OrderFeed_number')]")
    IN_PROGRESS_ORDER_LIST = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderList') and not(contains(@class, 'OrderFeed_orderListReady'))]//li")
    IN_PROGRESS_ORDER_NUMBER = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady')]//li[contains(@class, 'text_type_digits-default')]")
    ORDER_CARD = (By.XPATH, "//ul[contains(@class, 'OrderFeed_list')]//a[contains(@class, 'OrderHistory_link')]")
    ORDER_CARD_NUMBER = (By.XPATH, "//ul[contains(@class, 'OrderFeed_list')]//p[contains(@class, 'text_type_digits-default')]")
    CLOSE_ORDER_DETAILS_MODAL_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//button[contains(@class, 'Modal_modal__close')]")
    ORDER_DETAILS_COMPOSITION_HEADER = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//p[text()='Cостав']")