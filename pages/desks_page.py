from pages.base_page import BasePage
from pages.locators import desks_page_locators as loc


class DesksPage(BasePage):
    page_url = 'shop/category/desks-1'

    def items(self):
        return self.find_all(loc.desks_loc)
    
    def prices(self):
        return self.find_all(loc.prices_loc)

    def check_items_displayed(self):
        assert len(self.items()) > 0

    def check_all_items_have_price(self):
        assert len(self.items()) == len(self.prices())

    def check_all_items_have_img(self):
        items_img = self.find_all(loc.imgs_loc)
        assert len(self.items()) == len(items_img)

    def sort_by_price_low_to_high(self):
        sort_by_button = self.find(loc.sort_by_button_loc)
        sort_by_button.click()
        self.wait_for_clickable(loc.sort_by_price_loc)
        sort_by_price = self.find(loc.sort_by_price_loc)
        sort_by_price.click()

    def check_sorted_by_price_low_to_high(self):
        price_list = [float(price.text.replace(',', '')) for price in self.prices()]
        assert sorted(price_list) == price_list

    def add_desk_to_cart(self):
        desk = self.find(loc.desk_loc)
        self.move_to_elem(desk)
        add_desk = self.find(loc.add_desk_button_loc)
        add_desk.click()
        self.wait_for_clickable(loc.continue_button_loc)
        continue_button = self.find(loc.continue_button_loc)
        continue_button.click()

    def check_cart_counter_changed(self):
        qty = '1'
        self.wait_for_text(loc.cart_counter_loc, qty)
        cart_counter = self.find(loc.cart_counter_loc)
        assert cart_counter.text == qty
