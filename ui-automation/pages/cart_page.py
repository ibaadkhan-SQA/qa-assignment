from pages.item_list import ItemList


class CartPage(ItemList):
    def continue_shopping(self):
        self.page.get_by_test_id("continue-shopping").click()

    def checkout(self):
        self.page.get_by_test_id("checkout").click()
