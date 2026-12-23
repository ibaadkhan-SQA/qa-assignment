from playwright.sync_api import Download, Page

from pages.item_list import ItemList


class CheckoutPage(ItemList):
    """The three checkout steps: customer details, overview, confirmation."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.error = page.get_by_test_id("error")
        self.subtotal = page.get_by_test_id("subtotal-label")
        self.tax = page.get_by_test_id("tax-label")
        self.total = page.get_by_test_id("total-label")
        self.confirmation = page.get_by_test_id("complete-header")

    def submit_details(self, first_name: str, last_name: str, postal_code: str):
        self.page.get_by_test_id("firstName").fill(first_name)
        self.page.get_by_test_id("lastName").fill(last_name)
        self.page.get_by_test_id("postalCode").fill(postal_code)
        self.page.get_by_test_id("continue").click()

    def dismiss_error(self):
        self.page.get_by_test_id("error-button").click()

    def finish(self):
        self.page.get_by_test_id("finish").click()

    def download_receipt(self) -> Download:
        with self.page.expect_download() as download_info:
            self.page.get_by_test_id("generate-pdf-order").click()
        return download_info.value

    def back_to_products(self):
        self.page.get_by_test_id("back-to-products").click()
