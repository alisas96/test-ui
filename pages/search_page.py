from pages.base_page import BasePage
from pages.locators import search_page_locators as search_loc


class SearchPage(BasePage):
	def check_requested_item_found(self, requested_text):
		self.wait_for_visible(search_loc.item_found_loc)
		item_found = self.find(search_loc.item_found_loc)
		assert requested_text in item_found.text.lower()
