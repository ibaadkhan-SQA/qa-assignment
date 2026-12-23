from pages.item_list import ItemList


class ProductDetailsPage(ItemList):
    """One product's own page. It uses the same row markup as the product lists."""

    def back_to_products(self):
        self.page.get_by_test_id("back-to-products").click()
