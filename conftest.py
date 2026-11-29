"""Shared pytest fixtures. pytest loads this file automatically, so tests never import it.

Fixtures from pytest-playwright that we use: `playwright`, `page`.
Our own fixtures: `logged_in_page`, `api`.
"""

import pytest
from playwright.sync_api import Page, Playwright

from config import API_BASE_URL
from data.test_data import PASSWORD, STANDARD_USER
from pages.login_page import LoginPage


@pytest.fixture(scope="session", autouse=True)
def use_data_test_attribute(playwright: Playwright):
    """Sauce Demo marks elements with data-test="...". This makes
    page.get_by_test_id("login-button") look for data-test instead of the default data-testid.
    autouse=True: runs automatically once per session, no test has to ask for it."""
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def logged_in_page(page: Page) -> Page:
    """Opens Sauce Demo and logs in as standard_user. Tests that need to start on the
    Products page ask for this fixture instead of repeating the login steps."""
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(STANDARD_USER, PASSWORD)
    return page


@pytest.fixture(scope="session")
def api(playwright: Playwright):
    """One HTTP client for all API tests, pointed at dummyjson.com.
    Code before `yield` is setup, code after it is teardown."""
    context = playwright.request.new_context(base_url=API_BASE_URL)
    yield context
    context.dispose()
