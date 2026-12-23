import re

import pytest
from playwright.sync_api import expect

from data.checkout import CUSTOMER
from data.products import BACKPACK, RED_SHIRT


@pytest.mark.smoke
def test_buy_two_products_and_download_receipt(products_page, header, cart_page, checkout_page):
    """The recorded flow (recordings/recorded_flow.py), with a check at each step."""
    products_page.add_to_cart(BACKPACK)
    products_page.add_to_cart(RED_SHIRT)
    expect(header.cart_badge).to_have_text("2")

    header.open_cart()
    expect(cart_page.names).to_have_text([BACKPACK, RED_SHIRT])

    cart_page.checkout()
    checkout_page.submit_details(**CUSTOMER)
    expect(checkout_page.names).to_have_text([BACKPACK, RED_SHIRT])

    checkout_page.finish()
    expect(checkout_page.confirmation).to_have_text("Thank you for your order!")

    receipt = checkout_page.download_receipt()
    assert re.fullmatch(r"swag-labs-order-\d{4}-\d{2}-\d{2}_\d{2}-\d{2}-\d{2}\.pdf", receipt.suggested_filename)
    assert receipt.path().read_bytes().startswith(b"%PDF-")

    checkout_page.back_to_products()
    expect(header.title).to_have_text("Products")
    expect(header.cart_badge).to_be_hidden()
