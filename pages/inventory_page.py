from decimal import Decimal

from components.product.product import Product
from page_factory.link import Link
from page_factory.select import Select
from page_factory.title import Title
from pages.base_page import BasePage


class InventoryPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.logo = Title(self.page, locator='div[class*="app_logo"]', name="Swag Labs")
        self.inventory_product = self.page.locator('[data-test="inventory-item"]')
        self.cart_link = Link(
            page=self.page,
            locator='[data-test="shopping-cart-link"]',
            name="Shopping cart link",
        )

        self.sort_select = Select(
            page=self.page,
            locator='[data-test="product-sort-container"]',
            name="Product sorting",
        )

        self.sort_options = {
            "az": (lambda p: p["name"].casefold(), False),
            "za": (lambda p: p["name"].casefold(), True),
            "lohi": (lambda p: Decimal(p["price"].replace("$", "")), False),
            "hilo": (lambda p: Decimal(p["price"].replace("$", "")), True),
        }

    def check_inventory_page(self):
        self.logo.should_be_visible()
        self.logo.should_have_text("Swag Labs")

    def check_products(self):
        products_count = self.inventory_product.count()

        assert products_count > 0, "На странице отсутствуют товары"

        for i in range(products_count):
            product = Product(page=self.page, parent=self.inventory_product.nth(i))
            product.check_product()

    def add_product_to_cart(self, product_index: int = 0):
        product = Product(
            page=self.page, parent=self.inventory_product.nth(product_index)
        )
        product_name = product.get_product_name()
        product_price = product.get_product_price()

        product.add_to_cart()

        return product_name, product_price

    def check_cart_with_product(self, total: str):
        self.cart_link.should_have_text(total)

    def check_cart_empty(self):
        self.cart_link.should_have_text()

    def get_products_data(self) -> list[dict[str, str]]:
        self.wait_for_element_visible(self.inventory_product.first)
        products: list[dict[str, str]] = []

        products_count = self.inventory_product.count()
        self.check_first_gt_second(products_count, 0)

        for i in range(products_count):
            product = Product(
                page=self.page,
                parent=self.inventory_product.nth(i),
            )

            products.append(
                {
                    "name": product.get_product_name(),
                    "price": product.get_product_price(),
                }
            )

        return products

    def sort_products(self, sort_value: str) -> None:
        self.sort_select.select_option(sort_value)

    def should_be_sorted(
        self, sort_value: str, original_products: list[dict[str, str]]
    ) -> None:
        actual_products = self.get_products_data()

        try:
            key, reverse = self.sort_options[sort_value]
        except KeyError:
            raise ValueError(f"Неизвестный тип сортировки: {sort_value}")

        key, reverse = self.sort_options[sort_value]

        expected_products = sorted(
            original_products,
            key=key,
            reverse=reverse,
        )
        self.check_equal(actual_products, expected_products)
