from playwright.sync_api import Page

from pages.base_page import BasePage


class InventoryPage(BasePage):
    """The 'Products' page shown after login."""

    path = "/inventory.html"

    def __init__(self, page: Page):
        super().__init__(page)
        self.title = page.get_by_test_id("title")
        self.sort_dropdown = page.get_by_test_id("product-sort-container")
        self.item_names = page.get_by_test_id("inventory-item-name")
        self.item_prices = page.get_by_test_id("inventory-item-price")
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")
        self.cart_link = page.get_by_test_id("shopping-cart-link")

    def sort_by(self, option_value: str):
        """option_value is one of: 'az', 'za', 'lohi', 'hilo'."""
        self.sort_dropdown.select_option(option_value)

    def get_item_names(self) -> list[str]:
        return self.item_names.all_inner_texts()

    def get_item_prices(self) -> list[float]:
        # "$29.99" -> 29.99
        return [float(price.replace("$", "")) for price in self.item_prices.all_inner_texts()]

    def add_to_cart(self, product_name: str):
        # Find the product card that contains this name, then click its button.
        product_card = self.page.get_by_test_id("inventory-item").filter(has_text=product_name)
        product_card.get_by_role("button", name="Add to cart").click()

    def remove_from_cart(self, product_name: str):
        product_card = self.page.get_by_test_id("inventory-item").filter(has_text=product_name)
        product_card.get_by_role("button", name="Remove").click()

    def go_to_cart(self):
        self.cart_link.click()
