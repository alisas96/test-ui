from selenium.webdriver.common.by import By


desks_loc = (By.CSS_SELECTOR, ".text-primary")
prices_loc = (By.CSS_SELECTOR, ".oe_currency_value")
imgs_loc = (By.CSS_SELECTOR, '[itemprop="image"]')
sort_by_button_loc = (By.CSS_SELECTOR, ".o_sortby_dropdown .dropdown-toggle")
sort_by_price_loc = (
    By.CSS_SELECTOR,
    '.dropdown-item[href="/shop?order=list_price+asc&category=1"]',
)
desk_loc = (By.CSS_SELECTOR, '.text-primary')
add_desk_button_loc = (By.CSS_SELECTOR, '.a-submit')
cart_counter_loc = (By.CSS_SELECTOR, 'sup')
continue_button_loc = (By.CSS_SELECTOR, ".btn-secondary")
