import pytest
from selenium import webdriver
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.search_page import SearchPage
from pages.desks_page import DesksPage
from pages.locators import product_page_locators as prod_loc
from pages.locators import cart_page_locators as cart_loc


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


@pytest.fixture()
def product_page(driver):
    return ProductPage(driver)


@pytest.fixture()
def cart_page(driver):
    return CartPage(driver)


@pytest.fixture()
def search_page(driver):
    return SearchPage(driver)


@pytest.fixture()
def desks_page(driver):
    return DesksPage(driver)


@pytest.fixture()
def add_item_to_cart(product_page):
    product_page.open_page()
    product_page.add_to_cart('1', prod_loc.add_to_cart_button_loc, prod_loc.cart_counter_loc)


@pytest.fixture()
def opened_cart(cart_page):
    cart_page.open_page()


@pytest.fixture()
def opened_product(product_page):
    product_page.open_page()


@pytest.fixture()
def opened_desks(desks_page):
    desks_page.open_page()
