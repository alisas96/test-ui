from pages.locators import product_page_locators as prod_loc
from pages.locators import cart_page_locators as cart_loc
from pages.locators import search_page_locators as search_loc


def test_add_item_to_cart(opened_product, product_page, cart_page):
    chosen_item_text = product_page.get_item_name_text(prod_loc.item_loc)
    product_page.add_to_cart('1', prod_loc.add_to_cart_button_loc, prod_loc.cart_counter_loc)
    product_page.open_cart(prod_loc.cart_loc)
    cart_page.check_chosen_item_in_cart(chosen_item_text, cart_loc.item_in_cart_loc)


def test_add_qty_to_cart(opened_product, product_page):
    qty_of_items = "3"
    product_page.insert_qty_of_items(qty_of_items, prod_loc.qty_input_loc)
    product_page.add_to_cart(qty_of_items, prod_loc.add_to_cart_button_loc, prod_loc.cart_counter_loc)
    product_page.check_cart_counter_equals_qty_of_items(qty_of_items, prod_loc.cart_counter_loc)


def test_search_string_is_working(opened_product, product_page, search_page):
    requested_text = "software"
    product_page.enter_item_name_in_search_string(requested_text, prod_loc.search_string_loc)
    search_page.check_requested_item_found(requested_text, search_loc.item_found_loc)
