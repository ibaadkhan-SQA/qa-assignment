import pytest
from playwright.sync_api import Page, expect

from data.users import PASSWORD, STANDARD_USER
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.header import Header
from pages.login_page import LoginPage
from pages.product_details_page import ProductDetailsPage
from pages.products_page import ProductsPage


@pytest.fixture(scope="session", autouse=True)
def use_data_test_attribute(playwright):
    """Make get_by_test_id() look for the site's data-test attribute."""
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    login_page = LoginPage(page)
    login_page.open()
    return login_page


@pytest.fixture
def header(page: Page) -> Header:
    return Header(page)


@pytest.fixture
def products_page(page: Page, login_page: LoginPage, header: Header) -> ProductsPage:
    """Products page, already logged in as the standard user."""
    login_page.login(STANDARD_USER, PASSWORD)
    expect(header.title).to_have_text("Products")
    return ProductsPage(page)


@pytest.fixture
def product_details_page(page: Page) -> ProductDetailsPage:
    return ProductDetailsPage(page)


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    return CartPage(page)


@pytest.fixture
def checkout_page(page: Page) -> CheckoutPage:
    return CheckoutPage(page)
