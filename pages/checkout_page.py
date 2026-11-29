from playwright.sync_api import Page

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Covers the three checkout screens: your information -> overview -> complete."""

    path = "/checkout-step-one.html"

    def __init__(self, page: Page):
        super().__init__(page)
        # Step 1: your information
        self.first_name_input = page.get_by_test_id("firstName")
        self.last_name_input = page.get_by_test_id("lastName")
        self.postal_code_input = page.get_by_test_id("postalCode")
        self.continue_button = page.get_by_test_id("continue")
        self.error_message = page.get_by_test_id("error")
        # Step 2: overview
        self.item_total = page.get_by_test_id("subtotal-label")
        self.finish_button = page.get_by_test_id("finish")
        # Step 3: complete
        self.complete_header = page.get_by_test_id("complete-header")

    def fill_information(self, first_name: str, last_name: str, postal_code: str):
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()

    def finish(self):
        self.finish_button.click()
