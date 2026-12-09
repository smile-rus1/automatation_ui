from playwright.sync_api import Page

from page_factory.button import Button
from page_factory.div import Div
from page_factory.link import Link


class CartItem:
    def __init__(self, page: Page):
        self.page = page

        self.product_link = Link(
            page=page,
            locator='a div[class*="inventory_item_name"]',
            name="Product name card",
        )

        self.product_price = Div(
            page=page,
            locator='[data-test="inventory-item-price"]',
            name="Product price",
        )

        self.product_card = Div(
            page=page, locator='[data-test="inventory-item"]', name="Product card"
        )

    def get_product_card(self, product_name: str) -> Div:
        return Div(
            page=self.page,
            locator=f'[data-test="inventory-item"]:has-text("{product_name}")',
            name=f"Product card: {product_name}",
        )

    def should_contain_product(self, product_name: str):
        product = self.get_product_card(product_name)

        product_name_element = Link(
            page=product.get_locator(),
            locator='a [data-test="inventory-item-name"]',
            name="Product name",
        )

        product_name_element.should_have_text(product_name)

    def should_contain_price(self, product_name: str, price: str):
        product = self.get_product_card(product_name)

        product_price = Div(
            page=product.get_locator(),
            locator='[data-test="inventory-item-price"]',
            name="Product price",
        )

        product_price.should_have_text(price)

    def remove_from_cart(self, product_name: str) -> None:
        product = self.get_product_card(product_name)

        remove_button = Button(
            page=product.get_locator(),
            locator="button.cart_button",
            name="Remove button",
        )
        remove_button.click()

    def should_not_in_cart(self, product_name: str):
        self.get_product_card(product_name).should_not_visible()
    
    def get_total_products(self) -> int:
        return self.product_card.get_locator().count()
    