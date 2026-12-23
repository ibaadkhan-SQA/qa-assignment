from playwright.sync_api import Page


class Header:
    """Title bar, cart icon and menu shared by every page after login."""

    def __init__(self, page: Page):
        self.page = page
        self.title = page.get_by_test_id("title")
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")

    def open_cart(self):
        self.page.get_by_test_id("shopping-cart-link").click()

    def logout(self):
        self.page.get_by_role("button", name="Open Menu").click()
        self.page.get_by_test_id("logout-sidebar-link").click()
