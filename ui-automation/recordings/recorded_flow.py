import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://www.saucedemo.com/")
    page.get_by_test_id("username").click()
    page.get_by_test_id("username").fill("standard_user")
    page.get_by_test_id("password").click()
    page.get_by_test_id("password").fill("secret_sauce")
    page.get_by_test_id("login-button").click()
    page.get_by_test_id("add-to-cart-sauce-labs-backpack").click()
    page.get_by_test_id("add-to-cart-test.allthethings()-t-shirt-(red)").click()
    page.get_by_test_id("shopping-cart-link").click()
    page.get_by_test_id("checkout").click()
    page.get_by_test_id("firstName").click()
    page.get_by_test_id("firstName").fill("test")
    page.get_by_test_id("lastName").click()
    page.get_by_test_id("lastName").fill("ibaad")
    page.get_by_test_id("postalCode").click()
    page.get_by_test_id("postalCode").fill("001")
    page.get_by_test_id("continue").click()
    page.get_by_test_id("finish").click()
    with page.expect_download() as download_info:
        page.get_by_test_id("generate-pdf-order").click()
    download = download_info.value
    page.get_by_test_id("back-to-products").click()
