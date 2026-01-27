from pages.base_page import BasePage
from pages.locators import desks_page_locators as desks_loc


class DesksPage(BasePage):
    page_url = "shop/category/desks-1"

    def items(self):
        return self.find_all(desks_loc.desks_loc)

    def prices(self):
        return self.find_all(desks_loc.prices_loc)

    def check_items_displayed(self):
        assert len(self.items()) > 0

    def check_all_items_have_price(self):
        assert len(self.items()) == len(self.prices())

    def check_all_items_have_img(self):
        assert len(self.items()) == len(self.find_all(desks_loc.imgs_loc))

    def sort_by_price_low_to_high(self):
        sort_by_button = self.find(desks_loc.sort_by_button_loc)
        sort_by_button.click()
        self.wait_for_clickable(desks_loc.sort_by_price_loc)
        sort_by_price = self.find(desks_loc.sort_by_price_loc)
        sort_by_price.click()

    def check_sorted_by_price_low_to_high(self):
        price_list = [float(price.text.replace(",", "")) for price in self.prices()]
        assert sorted(price_list) == price_list

    def add_desk_to_cart(self):
        first_desk = self.find(desks_loc.desks_loc)
        self.move_to_elem(first_desk)
        add_desk = self.find(desks_loc.add_desk_button_loc)
        add_desk.click()
        self.wait_for_clickable(desks_loc.continue_button_loc)
        continue_button = self.find(desks_loc.continue_button_loc)
        continue_button.click()
