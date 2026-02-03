from playwright.sync_api import Page


class InventoryPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.title = page.locator(".title")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.sort_select = page.locator(".product_sort_container")

    def add_item(self, item_name: str) -> None:
        self.page.locator(".inventory_item", has_text=item_name).locator("button").click()

    def remove_item(self, item_name: str) -> None:
        self.page.locator(".inventory_item", has_text=item_name).locator("button").click()

    def open_cart(self) -> None:
        self.page.locator(".shopping_cart_link").click()

    def get_cart_count(self) -> int:
        if self.cart_badge.count() == 0:
            return 0
        return int(self.cart_badge.inner_text())

    def sort_by(self, option_text: str) -> None:
        self.sort_select.select_option(label=option_text)

    def get_item_names(self) -> list[str]:
        return self.page.locator(".inventory_item_name").all_inner_texts()
