from pages.base_page import BasePage


class DesksPage(BasePage):
    page_url = 'shop/category/desks-1'

    def items(self, locator):
        return self.find_all(locator)
    
    def prices(self, locator):
        return self.find_all(locator)

    def check_items_displayed(self, locator):
        assert len(self.items(locator)) > 0

    def check_all_items_have_price(self, items_loc, prices_loc):
        assert len(self.items(items_loc)) == len(self.prices(prices_loc))

    def check_all_items_have_img(self, items_loc, img_loc):
        items_img = self.find_all(img_loc)
        assert len(self.items(items_loc)) == len(items_img)

    def sort_by_price_low_to_high(self, sort_by_button_loc, sort_by_price_loc):
        sort_by_button = self.find(sort_by_button_loc)
        sort_by_button.click()
        self.wait_for_clickable(sort_by_price_loc)
        sort_by_price = self.find(sort_by_price_loc)
        sort_by_price.click()

    def check_sorted_by_price_low_to_high(self, prices_loc):
        price_list = [float(price.text.replace(',', '')) for price in self.prices(prices_loc)]
        assert sorted(price_list) == price_list

    def add_desk_to_cart(self, first_item_loc, add_desk_button_loc, continue_button_loc):
        first_desk = self.find(first_item_loc)
        self.move_to_elem(first_desk)
        add_desk = self.find(add_desk_button_loc)
        add_desk.click()
        self.wait_for_clickable(continue_button_loc)
        continue_button = self.find(continue_button_loc)
        continue_button.click()
