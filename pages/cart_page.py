from pages.base_page import BasePage


class CartPage(BasePage):
    page_url = 'shop/cart'

    def check_chosen_item_in_cart(self, chosen_item_text, locator):
        item_in_cart = self.find(locator)
        assert item_in_cart.text == chosen_item_text

    def remove_item_from_cart(self, locator):
        remove_button = self.find(locator)
        remove_button.click()

    def check_cart_is_empty(self, item_in_cart_loc):
        self.wait_for_not_present(item_in_cart_loc)
        items = self.find_all(item_in_cart_loc)
        assert len(items) == 0

    def check_cart_is_not_empty(self, item_in_cart_loc):
        self.wait_for_present(item_in_cart_loc)
        items = self.find_all(item_in_cart_loc)
        assert len(items) > 0

    def go_to_checkout(self, locator):
        checkout_button = self.find(locator)
        checkout_button.click()

    def check_there_is_a_shipping_form(self):
        assert 'address' in self.driver.current_url
