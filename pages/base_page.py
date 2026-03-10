from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from locators.common_locators import CommonLocators
from data import Config
import allure


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.DEFAULT_TIMEOUT)

    @allure.step("Определение текущего браузера")
    def get_browser_name(self):
        return self.driver.capabilities['browserName']

    @allure.step("Определение видимости элемента в текущий момент")
    def wait_and_find_element(self, locator, timeout=None):
        wait = WebDriverWait(self.driver, timeout or Config.DEFAULT_TIMEOUT)
        wait.until(EC.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)
    
    @allure.step("Клик по элементу")
    def wait_and_click(self, locator):
        self.wait_for_element_to_disappear(CommonLocators.MODAL_OVERLAY)
        element = self.wait_and_find_element(locator)
        if self.get_browser_name().lower() == 'firefox':
            try:
                element.click()
            except:
                self.click_with_js(locator)
        else:
            element.click()
    
    @allure.step("Клик виртуальной мышью")
    def click_with_js(self, locator):
        element = self.wait_and_find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)
    
    @allure.step("Ожидание исчезновения элемента")
    def wait_for_element_to_disappear(self, locator):
        try:
            WebDriverWait(self.driver, Config.DEFAULT_TIMEOUT).until(
                EC.invisibility_of_element_located(locator)
            )
        except TimeoutException:
            pass
        except Exception:
            pass

    @allure.step("Заполнение формы текстом")
    def wait_and_send_keys(self, locator, text):
        element = self.wait_and_find_element(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Ожидание содержания текста в URL")
    def wait_url_contains(self, text):
        WebDriverWait(self.driver, Config.DEFAULT_TIMEOUT).until(EC.url_contains(text))

    @allure.step("Ожидание отсутствия текста в URL")
    def wait_url_not_contains(self, text):
        WebDriverWait(self.driver, Config.DEFAULT_TIMEOUT).until_not(EC.url_contains(text))

    @allure.step("Ожидание появления текста в элементе")
    def wait_for_text_in_element(self, locator, text, timeout=None):
        wait = WebDriverWait(self.driver, timeout or Config.DEFAULT_TIMEOUT)
        wait.until(EC.text_to_be_present_in_element(locator, text))

    @allure.step("Ожидание исчезновения текста из элемента")
    def wait_for_text_not_in_element(self, locator, text, timeout=None):
        wait = WebDriverWait(self.driver, timeout or Config.DEFAULT_TIMEOUT)
        wait.until_not(EC.text_to_be_present_in_element(locator, text))

    @allure.step("Получение текста элемента")
    def get_element_text(self, locator):
        return self.wait_and_find_element(locator).text

    @allure.step("Получение текстов всех элементов")
    def get_elements_texts(self, locator, timeout=None):
        self.wait_and_find_element(locator, timeout=timeout)
        elements = self.driver.find_elements(*locator)
        return [element.text for element in elements]

    @allure.step("Drag and drop элемента")
    def drag_and_drop_element(self, source_element, target_element):
        script = """
            function simulateHTLM5DragAndDrop(sourceNode, destinationNode) {
                var dataTransfer = new DataTransfer();
                var dragStartEvent = new DragEvent('dragstart', {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                });
                sourceNode.dispatchEvent(dragStartEvent);

                var dropEvent = new DragEvent('drop', {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                });
                destinationNode.dispatchEvent(dropEvent);

                var dragEndEvent = new DragEvent('dragend', {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                });
                sourceNode.dispatchEvent(dragEndEvent);
            }
            simulateHTLM5DragAndDrop(arguments[0], arguments[1]);
        """
        self.driver.execute_script(script, source_element, target_element)