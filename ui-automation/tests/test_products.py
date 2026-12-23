import pytest
from playwright.sync_api import expect


def test_all_products_are_listed_with_a_price(products_page):
    expect(products_page.items).to_have_count(6)
    prices = products_page.price_values()
    assert len(prices) == 6
    assert all(price > 0 for price in prices)


@pytest.mark.parametrize("option, descending", [("az", False), ("za", True)])
def test_sort_by_name(products_page, option, descending):
    expected = sorted(products_page.names.all_text_contents(), reverse=descending)
    products_page.sort_by(option)
    expect(products_page.names).to_have_text(expected)


@pytest.mark.parametrize("option, descending", [("lohi", False), ("hilo", True)])
def test_sort_by_price(products_page, option, descending):
    expected = sorted(products_page.price_values(), reverse=descending)
    products_page.sort_by(option)
    expect(products_page.prices).to_have_text([f"${price:.2f}" for price in expected])
