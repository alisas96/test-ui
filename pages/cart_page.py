from pages.base_page import BasePage
from pages.locators import cart_page_locators as cart_loc


class CartPage(BasePage):
    page_url = 'shop/cart'

    def check_chosen_item_in_cart(self, chosen_item_text):
        item_in_cart = self.find(cart_loc.item_in_cart_loc)
        assert item_in_cart.text == chosen_item_text

    def remove_item_from_cart(self):
        remove_button = self.find(cart_loc.item_in_cart_loc)
        remove_button.click()

    def check_cart_is_empty(self):
        self.wait_for_not_present(cart_loc.item_in_cart_loc)
        items = self.find_all(cart_loc.item_in_cart_loc)
        assert len(items) == 0

    def check_cart_is_not_empty(self):
        self.wait_for_present(cart_loc.item_in_cart_loc)
        items = self.find_all(cart_loc.item_in_cart_loc)
        assert len(items) > 0

    def go_to_checkout(self):
        checkout_button = self.find(cart_loc.checkout_button_loc)
        checkout_button.click()

    def check_there_is_a_shipping_form(self):
        assert 'address' in self.driver.current_url
