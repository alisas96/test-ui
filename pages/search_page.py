from pages.base_page import BasePage
from pages.locators import search_page_locators as loc

class SearchPage(BasePage):
	def check_requested_item_found(self, requested_text):
		self.wait_for_visible(loc.item_found_loc)
		item_found = self.find(loc.item_found_loc)
		assert requested_text in item_found.text.lower()
