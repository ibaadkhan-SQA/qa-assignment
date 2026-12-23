from playwright.sync_api import expect

from data.products import BACKPACK, RED_SHIRT


def test_product_can_be_removed_from_the_products_page(products_page, header):
    products_page.add_to_cart(BACKPACK)
    expect(header.cart_badge).to_have_text("1")

    products_page.remove(BACKPACK)
    expect(header.cart_badge).to_be_hidden()


def test_continue_shopping_keeps_the_cart(products_page, header, cart_page):
    products_page.add_to_cart(BACKPACK)
    header.open_cart()
    expect(header.title).to_have_text("Your Cart")

    cart_page.continue_shopping()
    expect(header.title).to_have_text("Products")
    expect(header.cart_badge).to_have_text("1")


def test_product_can_be_removed_from_the_cart(products_page, header, cart_page):
    products_page.add_to_cart(BACKPACK)
    products_page.add_to_cart(RED_SHIRT)
    header.open_cart()

    cart_page.remove(BACKPACK)
    expect(cart_page.names).to_have_text([RED_SHIRT])
    expect(header.cart_badge).to_have_text("1")


def test_cart_contents_survive_a_reload(page, products_page, header, cart_page):
    products_page.add_to_cart(BACKPACK)
    header.open_cart()
    page.reload()
    expect(cart_page.names).to_have_text([BACKPACK])
