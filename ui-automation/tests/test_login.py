import re

import pytest
from playwright.sync_api import expect

from data.users import LOCKED_OUT_USER, PASSWORD, STANDARD_USER


@pytest.mark.smoke
def test_standard_user_can_log_in(page, login_page, header):
    login_page.login(STANDARD_USER, PASSWORD)
    expect(page).to_have_url(re.compile(r"/inventory\.html"))
    expect(header.title).to_have_text("Products")


@pytest.mark.parametrize(
    "username, password, error",
    [
        pytest.param(LOCKED_OUT_USER, PASSWORD, "Sorry, this user has been locked out", id="locked_out_user"),
        pytest.param(STANDARD_USER, "wrong", "Username and password do not match", id="wrong_password"),
        pytest.param("", PASSWORD, "Username is required", id="empty_username"),
        pytest.param(STANDARD_USER, "", "Password is required", id="empty_password"),
    ],
)
def test_login_is_rejected(login_page, username, password, error):
    login_page.login(username, password)
    expect(login_page.error).to_contain_text(error)


def test_user_can_log_in_after_a_wrong_password(login_page, header):
    login_page.login(STANDARD_USER, "wrong")
    expect(login_page.error).to_contain_text("Username and password do not match")

    login_page.login(STANDARD_USER, PASSWORD)
    expect(header.title).to_have_text("Products")


def test_logout_ends_the_session(page, products_page, header, login_page):
    header.logout()
    expect(login_page.login_button).to_be_visible()

    page.goto("/inventory.html")
    expect(login_page.error).to_contain_text("You can only access '/inventory.html' when you are logged in")
