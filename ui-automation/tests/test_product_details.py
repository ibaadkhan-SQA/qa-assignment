from playwright.sync_api import expect

from data.products import BIKE_LIGHT


def test_details_match_the_product_list(products_page, product_details_page, header):
    price = products_page.item(BIKE_LIGHT).get_by_test_id("inventory-item-price").inner_text()

    products_page.open_product(BIKE_LIGHT)
    expect(product_details_page.names).to_have_text([BIKE_LIGHT])
    expect(product_details_page.prices).to_have_text([price])

    product_details_page.back_to_products()
    expect(header.title).to_have_text("Products")


def test_product_can_be_removed_from_its_details_page(products_page, product_details_page, header):
    products_page.add_to_cart(BIKE_LIGHT)
    products_page.open_product(BIKE_LIGHT)
    expect(product_details_page.names).to_have_text([BIKE_LIGHT])

    product_details_page.remove(BIKE_LIGHT)
    expect(header.cart_badge).to_be_hidden()
