from pages.base_page import BasePage
from pages.locators import cart_page_locators as loc

class CartPage(BasePage):
    page_url = 'shop/cart'

    def check_chosen_item_in_cart(self, chosen_item_text):
        item_in_cart = self.find(loc.item_in_cart_loc)
        assert item_in_cart.text == chosen_item_text

    def remove_item_from_cart(self):
        remove_button = self.find(loc.remove_button_loc)
        remove_button.click()

    def check_cart_is_empty(self):
        text = 'Your cart is empty!'
        self.wait_for_text(loc.cart_is_empty_loc, text)
        cart_is_empty = self.find(loc.cart_is_empty_loc)
        cart_is_empty.click()
        assert cart_is_empty.text == text

    def check_cart_is_not_empty(self):
        assert 'Your cart is empty!' not in self.driver.page_source

    def go_to_checkout(self):
        checkout_button = self.find(loc.checkout_button_loc)
        checkout_button.click()

    def check_there_is_a_shipping_form(self):
        assert 'Fill in your address' in self.driver.page_source
