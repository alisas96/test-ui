from pages.base_page import BasePage


class SearchPage(BasePage):
	def check_requested_item_found(self, requested_text, item_found_loc):
		self.wait_for_visible(item_found_loc)
		item_found = self.find(item_found_loc)
		assert requested_text in item_found.text.lower()
