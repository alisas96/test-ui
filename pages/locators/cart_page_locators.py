from selenium.webdriver.common.by import By


item_in_cart_loc = (By.CSS_SELECTOR, "h6")
remove_button_loc = (By.CSS_SELECTOR, ".js_delete_product.small")
cart_is_empty_loc = (By.CSS_SELECTOR, ".js_cart_lines")
checkout_button_loc = (By.CSS_SELECTOR, '[name="website_sale_main_button"]')
