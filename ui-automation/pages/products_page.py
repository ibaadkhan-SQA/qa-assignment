from pages.item_list import ItemList


class ProductsPage(ItemList):
    def add_to_cart(self, name: str):
        self.item(name).get_by_role("button", name="Add to cart").click()

    def open_product(self, name: str):
        self.item(name).get_by_test_id("inventory-item-name").click()

    def sort_by(self, option: str):
        """Options: az, za, lohi, hilo."""
        self.page.get_by_test_id("product-sort-container").select_option(option)
