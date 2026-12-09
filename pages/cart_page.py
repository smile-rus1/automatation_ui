from playwright.sync_api import Page

from components.cart_item.cart_item import CartItem
from page_factory.button import Button
from pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.product_cart = CartItem(page=self.page)
        self.checkout_button = Button(
            page=page, locator="[data-test='checkout']", name="Checkout Button"
        )

    def should_contain_product(self, product_name: str, price: str):
        self.product_cart.should_contain_product(product_name)
        self.product_cart.should_contain_price(product_name, price)

    def remove_from_cart(self, product_name: str):
        self.product_cart.remove_from_cart(product_name)
        self.product_cart.should_not_in_cart(product_name)

    def open_checkout_page(self):
        self.checkout_button.should_be_visible()
        self.checkout_button.click()
        self.check_url("checkout-step-one.html")

    def should_contain_products(self, products: list[dict[str, str]]):
        expected_count = len(products)
        total_produtcts_in_carts = self.product_cart.get_total_products()
        self.check_equal(total_produtcts_in_carts, expected_count)

        for product in products:
            self.should_contain_product(
                product_name=product["product_name"],
                price=product["product_price"]
            )
