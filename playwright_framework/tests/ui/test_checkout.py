import pytest

from playwright_framework.config import config
from playwright_framework.pages.cart_page import CartPage
from playwright_framework.pages.checkout_page import CheckoutPage
from playwright_framework.pages.inventory_page import InventoryPage
from playwright_framework.pages.login_page import LoginPage


@pytest.mark.ui
@pytest.mark.regression
def test_complete_checkout_flow(page, base_url) -> None:
    login_page = LoginPage(page)
    login_page.load(base_url)
    login_page.login(config.STANDARD_USER, config.PASSWORD)

    inventory_page = InventoryPage(page)
    inventory_page.add_item(config.PRODUCTS["backpack"])
    inventory_page.add_item(config.PRODUCTS["bolt_tshirt"])
    inventory_page.open_cart()

    cart_page = CartPage(page)
    cart_items = cart_page.get_cart_items()
    assert config.PRODUCTS["backpack"] in cart_items
    assert config.PRODUCTS["bolt_tshirt"] in cart_items

    cart_page.checkout()

    checkout_page = CheckoutPage(page)
    checkout_page.fill_information(**config.CHECKOUT_INFO)
    checkout_page.finish()

    assert checkout_page.get_completion_message() == "Thank you for your order!"
