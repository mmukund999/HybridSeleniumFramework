import pytest

from playwright_framework.config import config
from playwright_framework.pages.inventory_page import InventoryPage
from playwright_framework.pages.login_page import LoginPage


@pytest.mark.ui
@pytest.mark.smoke
def test_login_success(page, base_url) -> None:
    login_page = LoginPage(page)
    login_page.load(base_url)
    login_page.login(config.STANDARD_USER, config.PASSWORD)

    inventory_page = InventoryPage(page)
    assert inventory_page.title.inner_text() == "Products"


@pytest.mark.ui
def test_login_invalid_credentials(page, base_url) -> None:
    login_page = LoginPage(page)
    login_page.load(base_url)
    login_page.login("invalid_user", "bad_password")

    assert "Username and password do not match" in login_page.get_error_message()


@pytest.mark.ui
def test_login_locked_out_user(page, base_url) -> None:
    login_page = LoginPage(page)
    login_page.load(base_url)
    login_page.login(config.LOCKED_OUT_USER, config.PASSWORD)

    assert "Sorry, this user has been locked out" in login_page.get_error_message()
