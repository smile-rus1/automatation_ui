import allure
import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage


@allure.feature("Корзина")
@pytest.mark.usefixtures("auth_user")
class TestCart:
    @pytest.mark.cart
    @pytest.mark.regression
    @allure.severity(allure.severity_level.BLOCKER)
    def test_add_to_cart_product(
        self, inventory_page: InventoryPage, cart_page: CartPage
    ):
        product_name, product_price = inventory_page.add_product_to_cart()
        inventory_page.check_cart_with_product("1")

        cart_page.visit("cart.html")
        cart_page.should_contain_product(product_name, product_price)
        cart_page.remove_from_cart(product_name)

    @pytest.mark.cart
    @pytest.mark.regression
    @allure.severity(allure.severity_level.CRITICAL)
    def test_add_many_products(
        self, inventory_page: InventoryPage, cart_page: CartPage
    ):
        products = []
        for product_index in range(3):
            product_name, product_price = inventory_page.add_product_to_cart(
                product_index
            )

            products.append(
                {"product_name": product_name, "product_price": product_price}
            )
        inventory_page.check_cart_with_product("3")

        cart_page.visit("cart.html")
        cart_page.should_contain_products(products)
