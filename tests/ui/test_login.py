import re

import pytest
from playwright.sync_api import Page, expect

from data.test_data import INVALID_LOGINS, PASSWORD, STANDARD_USER
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

pytestmark = pytest.mark.ui  # applies the "ui" marker to every test in this file


@pytest.mark.smoke
def test_login_page_loads(page: Page):
    login_page = LoginPage(page)
    login_page.open()

    expect(page).to_have_title("Swag Labs")
    expect(login_page.login_button).to_be_visible()


@pytest.mark.smoke
def test_valid_login_opens_products_page(page: Page):
    login_page = LoginPage(page)
    login_page.open()

    login_page.login(STANDARD_USER, PASSWORD)

    expect(page).to_have_url(re.compile(r".*/inventory\.html"))
    expect(InventoryPage(page).title).to_have_text("Products")


@pytest.mark.regression
@pytest.mark.parametrize("username, password, expected_error", INVALID_LOGINS)
def test_invalid_login_shows_error(page: Page, username, password, expected_error):
    """One test function, five data rows: pytest runs it five times."""
    login_page = LoginPage(page)
    login_page.open()

    login_page.login(username, password)

    expect(login_page.error_message).to_have_text(expected_error)
    expect(page).not_to_have_url(re.compile(r".*/inventory\.html"))
