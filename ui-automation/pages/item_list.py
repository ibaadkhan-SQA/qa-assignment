from playwright.sync_api import Locator, Page


class ItemList:
    """Product rows, which use the same markup on the products, cart and overview pages."""

    def __init__(self, page: Page):
        self.page = page
        self.items = page.get_by_test_id("inventory-item")
        self.names = page.get_by_test_id("inventory-item-name")
        self.prices = page.get_by_test_id("inventory-item-price")

    def item(self, name: str) -> Locator:
        return self.items.filter(has=self.page.get_by_text(name, exact=True))

    def remove(self, name: str):
        self.item(name).get_by_role("button", name="Remove").click()

    def price_values(self) -> list[float]:
        return [float(text.replace("$", "")) for text in self.prices.all_text_contents()]
