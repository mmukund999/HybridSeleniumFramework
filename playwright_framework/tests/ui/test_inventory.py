import pytest

from playwright_framework.config import config
from playwright_framework.pages.inventory_page import InventoryPage
from playwright_framework.pages.login_page import LoginPage


@pytest.mark.ui
def test_add_and_remove_items_from_inventory(page, base_url) -> None:
    login_page = LoginPage(page)
    login_page.load(base_url)
    login_page.login(config.STANDARD_USER, config.PASSWORD)

    inventory_page = InventoryPage(page)
    inventory_page.add_item(config.PRODUCTS["backpack"])
    inventory_page.add_item(config.PRODUCTS["bike_light"])

    assert inventory_page.get_cart_count() == 2

    inventory_page.remove_item(config.PRODUCTS["bike_light"])
    assert inventory_page.get_cart_count() == 1


@pytest.mark.ui
def test_sort_products_low_to_high(page, base_url) -> None:
    login_page = LoginPage(page)
    login_page.load(base_url)
    login_page.login(config.STANDARD_USER, config.PASSWORD)

    inventory_page = InventoryPage(page)
    inventory_page.sort_by("Price (low to high)")

    item_names = inventory_page.get_item_names()
    assert item_names[0] == "Sauce Labs Onesie"
