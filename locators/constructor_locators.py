from selenium.webdriver.common.by import By

class ConstructorLocators:
    CONSTRUCTOR_PAGE_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")
    INGREDIENT_FLUORESCENT_BUN = (By.XPATH, "//p[text()='Флюоресцентная булка R2-D3']")
    INGREDIENT_COUNTER = (By.XPATH, "//a[.//p[text()='Флюоресцентная булка R2-D3']]//p[contains(@class, 'counter_counter__num')]")
    INGREDIENT_DETAILS_TITLE = (By.XPATH, "//h2[text()='Детали ингредиента']")
    CLOSE_INGREDIENT_MODAL_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//button[contains(@class, 'Modal_modal__close')]")
    BUN_PLACEHOLDER_TOP = (By.XPATH, "//span[text()='Перетяните булочку сюда (верх)']")
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_NUMBER = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//h2[contains(@class, 'text_type_digits-large')]")
    CLOSE_ORDER_MODAL_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//button[contains(@class, 'Modal_modal__close_modified')]")