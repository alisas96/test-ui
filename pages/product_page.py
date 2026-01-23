from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage


class ProductPage(BasePage):
    page_url = 'shop/furn-9999-office-design-software-7'

    def add_to_cart(self, qty_of_items, add_to_cart_button_loc, cart_counter_loc):
        self.find(add_to_cart_button_loc).click()
        self.wait_for_text(cart_counter_loc, qty_of_items)

    def open_cart(self, cart_loc):
        self.find(cart_loc).click()
    
    def get_item_name_text(self, item_loc):
        return self.find(item_loc).text

    def insert_qty_of_items(self, qty_of_items, qty_input_loc):
        qty_input = self.find(qty_input_loc)
        qty_input.clear()
        qty_input.send_keys(qty_of_items)

    def enter_item_name_in_search_string(self, item_name, search_string_loc):
        search_string = self.find(search_string_loc)
        search_string.send_keys(item_name)
        search_string.send_keys(Keys.ENTER)    
