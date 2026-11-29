import pytest
from playwright.sync_api import Page, expect

from data.test_data import CUSTOMER
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage

pytestmark = pytest.mark.ui

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"


@pytest.mark.regression
def test_cart_shows_added_items(logged_in_page: Page):
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart(BACKPACK)
    inventory.add_to_cart(BIKE_LIGHT)

    inventory.go_to_cart()

    assert CartPage(logged_in_page).get_item_names() == [BACKPACK, BIKE_LIGHT]


@pytest.mark.smoke
def test_end_to_end_checkout(logged_in_page: Page):
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart(BACKPACK)
    inventory.add_to_cart(BIKE_LIGHT)
    inventory.go_to_cart()
    CartPage(logged_in_page).checkout()

    checkout = CheckoutPage(logged_in_page)
    checkout.fill_information(**CUSTOMER)  # ** unpacks the dict into keyword arguments

    # Backpack $29.99 + Bike Light $9.99 = $39.98 (before tax)
    expect(checkout.item_total).to_have_text("Item total: $39.98")

    checkout.finish()

    expect(checkout.complete_header).to_have_text("Thank you for your order!")


@pytest.mark.regression
@pytest.mark.parametrize(
    "first_name, last_name, postal_code, expected_error",
    [
        ("", "Tester", "560001", "Error: First Name is required"),
        ("Apoorva", "", "560001", "Error: Last Name is required"),
        ("Apoorva", "Tester", "", "Error: Postal Code is required"),
    ],
)
def test_checkout_requires_all_fields(
    logged_in_page: Page, first_name, last_name, postal_code, expected_error
):
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart(BACKPACK)
    inventory.go_to_cart()
    CartPage(logged_in_page).checkout()

    checkout = CheckoutPage(logged_in_page)
    checkout.fill_information(first_name, last_name, postal_code)

    expect(checkout.error_message).to_have_text(expected_error)
