from pages.locators import desks_page_locators as desks_loc


def test_items_displayed_with_name_and_img(opened_desks, desks_page):
    desks_page.check_items_displayed(desks_loc.desks_loc)
    desks_page.check_all_items_have_price(desks_loc.desks_loc, desks_loc.prices_loc)
    desks_page.check_all_items_have_img(desks_loc.desks_loc, desks_loc.imgs_loc)


def test_sort_by_price_low_to_high(opened_desks, desks_page):
    desks_page.sort_by_price_low_to_high(desks_loc.sort_by_button_loc, desks_loc.sort_by_price_loc)
    desks_page.check_sorted_by_price_low_to_high(desks_loc.prices_loc)


def test_add_to_cart_from_desks_page(opened_desks, desks_page):
	desks_page.add_desk_to_cart(desks_loc.desks_loc, desks_loc.add_desk_button_loc, desks_loc.continue_button_loc)
	desks_page.check_cart_counter_equals_qty_of_items('1', desks_loc.cart_counter_loc)
