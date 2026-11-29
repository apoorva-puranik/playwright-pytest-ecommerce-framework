import pytest
from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage

pytestmark = pytest.mark.ui


@pytest.mark.regression
@pytest.mark.parametrize("option", ["az", "za"])
def test_sort_by_name(logged_in_page: Page, option):
    inventory = InventoryPage(logged_in_page)

    inventory.sort_by(option)

    names = inventory.get_item_names()
    assert names == sorted(names, reverse=(option == "za"))


@pytest.mark.regression
@pytest.mark.parametrize("option", ["lohi", "hilo"])
def test_sort_by_price(logged_in_page: Page, option):
    inventory = InventoryPage(logged_in_page)

    inventory.sort_by(option)

    prices = inventory.get_item_prices()
    assert prices == sorted(prices, reverse=(option == "hilo"))


@pytest.mark.smoke
def test_add_item_updates_cart_badge(logged_in_page: Page):
    inventory = InventoryPage(logged_in_page)

    inventory.add_to_cart("Sauce Labs Backpack")

    expect(inventory.cart_badge).to_have_text("1")


@pytest.mark.regression
def test_remove_item_clears_cart_badge(logged_in_page: Page):
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart("Sauce Labs Backpack")

    inventory.remove_from_cart("Sauce Labs Backpack")

    expect(inventory.cart_badge).to_be_hidden()
