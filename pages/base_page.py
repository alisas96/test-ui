from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from pages.locators import desks_page_locators as desks_loc


class BasePage:
    base_url = 'http://testshop.qa-practice.com/'
    page_url = None

    TIMEOUT = 10

    def __init__(self, driver: WebDriver):
        self.driver = driver

    def open_page(self):
        self.driver.get(f'{self.base_url}{self.page_url}')

    def find(self, locator):
        return self.driver.find_element(*locator)

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    def wait(self):
        return WebDriverWait(self.driver, self.TIMEOUT)

    def wait_for_text(self, locator, text):
        self.wait().until(
            EC.text_to_be_present_in_element(locator, text)
        )

    def wait_for_visible(self, locator):
        self.wait().until(EC.visibility_of_element_located(locator))

    def wait_for_clickable(self, locator):
        self.wait().until(EC.element_to_be_clickable(locator))

    def wait_for_present(self, locator):
        self.wait().until(EC.presence_of_element_located(locator))

    def wait_for_not_present(self, locator):
        self.wait().until_not(EC.presence_of_element_located(locator))

    def move_to_elem(self, element):
        actions = ActionChains(self.driver)
        actions.move_to_element(element).perform()

    def check_cart_counter_equals_qty_of_items(self, qty):
        self.wait_for_text(desks_loc.cart_counter_loc, qty)
        cart_counter = self.find(desks_loc.cart_counter_loc)
        assert cart_counter.text == qty
