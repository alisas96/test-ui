from selenium.webdriver.common.by import By


item_loc = (By.CSS_SELECTOR, "h1")
add_to_cart_button_loc = (By.CSS_SELECTOR, "#add_to_cart")
cart_counter_loc = (By.CSS_SELECTOR, "sup")
cart_loc = (By.CSS_SELECTOR, '[aria-label="eCommerce cart"].text-center')
qty_input_loc = (By.CSS_SELECTOR, ".quantity")
search_string_loc = (By.CSS_SELECTOR, ".me-sm-2 input")
