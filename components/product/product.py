from playwright.sync_api import Locator, Page

from page_factory.button import Button
from page_factory.div import Div
from page_factory.img import Img
from page_factory.link import Link


class Product:
    def __init__(self, page: Page, parent: Locator):
        self.page = page
        self.product_locator = parent  # тут можно убрать и просто пользоваться page и туда передавать карточку
        self.locator = '[data-test="inventory-item"]'

        self.image = Img(
            page=self.product_locator,
            locator='img[class*="inventory_item_img"]',
            name="Product image",
        )

        self.link = Link(
            page=self.product_locator,
            locator='div[class*="inventory_item_label"] a',
            name="Product link",
        )

        self.add_to_cart_button = Button(
            self.product_locator,
            locator="button.btn",
            name="Add to cart button",
        )
        self.product_price = Div(
            self.product_locator,
            locator="[data-test='inventory-item-price']",
            name="Product price",
        )

    @property
    def type_of(self) -> str:
        return "product"

    def check_product(self):
        self.image.should_have_img()
        self.link.should_be_visible()

    def add_to_cart(self):
        self.add_to_cart_button.click()
        self.add_to_cart_button.should_have_text("Remove")

    def get_product_name(self) -> str:
        return self.link.get_text()

    def get_product_price(self) -> str:
        return self.product_price.get_text()
