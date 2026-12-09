import allure
import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.order_page import OrderPage


@allure.feature("Оформление заказа")
@pytest.mark.usefixtures("auth_user")
class TestOrder:
    @allure.story("Заказ")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.order
    @pytest.mark.regression
    def test_succestul_order(
        self,
        inventory_page: InventoryPage,
        cart_page: CartPage,
        order_page: OrderPage,
        user_data: dict,
    ):
        product_name, product_price = inventory_page.add_product_to_cart()
        inventory_page.check_cart_with_product("1")

        cart_page.visit("cart.html")
        cart_page.should_contain_product(product_name, product_price)
        cart_page.open_checkout_page()

        order_page.fill_user_data(
            first_name=user_data["first_name"],
            last_name=user_data["last_name"],
            postal_code=user_data["postal_code"],
        )
        order_page.continue_checkout()
        order_page.check_url("checkout-step-two.html")
        order_page.should_contain_product(product_name, product_price)
        order_page.create_order()
        order_page.check_created_order()

    @allure.story("Заказ")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.order
    @pytest.mark.regression
    def test_order_with_empty_fields(
        self,
        cart_page: CartPage,
        order_page: OrderPage,
    ):
        cart_page.visit("cart.html")
        cart_page.open_checkout_page()

        order_page.continue_checkout()
        order_page.check_error_message("Error: First Name is required")
        order_page.check_url("checkout-step-one.html")

    @allure.story("Заказ")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.order
    @pytest.mark.regression
    def test_create_order_with_many_products(
        self,
        inventory_page: InventoryPage,
        cart_page: CartPage,
        order_page: OrderPage,
        user_data: dict,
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
        cart_page.open_checkout_page()

        order_page.fill_user_data(
            first_name=user_data["first_name"],
            last_name=user_data["last_name"],
            postal_code=user_data["postal_code"],
        )
        order_page.continue_checkout()
        order_page.check_url("checkout-step-two.html")

        order_page.should_contain_products(products)
        order_page.create_order()
        order_page.check_created_order()
