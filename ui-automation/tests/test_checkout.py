import pytest
from playwright.sync_api import expect

from data.checkout import CUSTOMER, REQUIRED_FIELDS
from data.products import BACKPACK, RED_SHIRT

TAX_RATE = 0.08  # saucedemo charges a flat 8%


@pytest.fixture(autouse=True)
def start_checkout(products_page, header, cart_page):
    """Every test here starts on the details form with two products in the cart."""
    products_page.add_to_cart(BACKPACK)
    products_page.add_to_cart(RED_SHIRT)
    header.open_cart()
    cart_page.checkout()


def test_overview_totals_add_up(checkout_page):
    checkout_page.submit_details(**CUSTOMER)
    expect(checkout_page.items).to_have_count(2)

    subtotal = sum(checkout_page.price_values())
    tax = subtotal * TAX_RATE
    expect(checkout_page.subtotal).to_have_text(f"Item total: ${subtotal:.2f}")
    expect(checkout_page.tax).to_have_text(f"Tax: ${tax:.2f}")
    expect(checkout_page.total).to_have_text(f"Total: ${subtotal + tax:.2f}")


@pytest.mark.parametrize("field, error", REQUIRED_FIELDS)
def test_customer_details_are_required(checkout_page, field, error):
    checkout_page.submit_details(**{**CUSTOMER, field: ""})
    expect(checkout_page.error).to_have_text(error)


def test_customer_details_can_be_corrected(checkout_page, header):
    checkout_page.submit_details("", "", "")
    expect(checkout_page.error).to_have_text("Error: First Name is required")

    checkout_page.dismiss_error()
    expect(checkout_page.error).to_be_hidden()

    checkout_page.submit_details(**CUSTOMER)
    expect(header.title).to_have_text("Checkout: Overview")


@pytest.mark.xfail(reason="Known bug: the form accepts fields that contain only a space", strict=True)
@pytest.mark.parametrize("field, error", REQUIRED_FIELDS)
def test_fields_with_only_a_space_are_rejected(checkout_page, field, error):
    checkout_page.submit_details(**{**CUSTOMER, field: " "})
    expect(checkout_page.error).to_have_text(error)
