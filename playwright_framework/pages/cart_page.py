from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.title = page.locator(".title")
        self.checkout_button = page.locator("#checkout")

    def get_cart_items(self) -> list[str]:
        return self.page.locator(".cart_item .inventory_item_name").all_inner_texts()

    def remove_item(self, item_name: str) -> None:
        self.page.locator(".cart_item", has_text=item_name).locator("button").click()

    def continue_shopping(self) -> None:
        self.page.locator("#continue-shopping").click()

    def checkout(self) -> None:
        self.checkout_button.click()
