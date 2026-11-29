from playwright.sync_api import Page

from config import UI_BASE_URL


class BasePage:
    """Parent class for all page objects: holds the Playwright page and shared helpers."""

    path = "/"  # each child page sets its own URL path

    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.goto(UI_BASE_URL + self.path)
