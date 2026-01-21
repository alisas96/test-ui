from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from pages.locators import product_page_locators as loc


class ProductPage(BasePage):
    page_url = 'shop/furn-9999-office-design-software-7'

    def add_to_cart(self, qty_of_items):
        self.find(loc.add_to_cart_button_loc).click()
        self.wait_for_text(loc.cart_counter_loc, qty_of_items)

    def open_cart(self):
        self.find(loc.cart_loc).click()
    
    def get_item_name_text(self):
        return self.find(loc.item_loc).text

    def insert_qty_of_items(self, qty_of_items):
        qty_input = self.find(loc.qty_input_loc)
        qty_input.clear()
        qty_input.send_keys(qty_of_items)

    def check_cart_counter_equals_qty_of_items(self, qty_of_items):
        cart_counter = self.find(loc.cart_counter_loc)
        assert cart_counter.text == qty_of_items

    def enter_item_name_in_search_string(self, item_name):
        search_string = self.find(loc.search_string_loc)
        search_string.send_keys(item_name)
        search_string.send_keys(Keys.ENTER)    
