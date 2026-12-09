from components.cart_item.cart_item import CartItem
from page_factory.button import Button
from page_factory.div import Div
from page_factory.h import h
from page_factory.input import Input
from pages.base_page import BasePage


class OrderPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.first_name_input = Input(page=page, locator="[data-test='firstName']", name="FirstName Input")
        self.last_name_input = Input(page=page, locator="[data-test='lastName']", name="LastName Input")
        self.postal_code = Input(page=page, locator="[data-test='postalCode']", name="PostalCode Input")
        self.continue_checkout_button = Button(page=page, locator="[data-test='continue']", name="Continue Checkout Button")

        self.product_cart = CartItem(page=self.page)

        self.product_name = Div(page=page, locator='a div[class*="inventory_item_name"]', name="Product name card")
        self.product_price = Div(page=page, locator='[data-test="inventory-item-price"]', name="Product price card")

        self.finish_button = Button(page=page, locator="[data-test='finish']", name="Finish Button")
        self.complete_header = h(page=page, locator="[data-test='complete-header']", name="Complete Header h2")
        self.error_header = h(page, locator="[data-test='error']", name="h3 Error")


    def fill_user_data(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.first_name_input.fill(first_name, first_name)
        self.last_name_input.fill(last_name, last_name)
        self.postal_code.fill(postal_code, postal_code)

    def continue_checkout(self):
        self.continue_checkout_button.should_be_visible()
        self.continue_checkout_button.click()

    def should_contain_product(self, product_name: str, price: str):
        # тут мб можно лучше сделать, вынести в отдельный компонент логику
        # какую-нибудь CartItemCollection <- CartItem
        # потому что есть повторяющаяся логика
        self.product_cart.should_contain_product(product_name)
        self.product_cart.should_contain_price(product_name, price)

    def should_contain_products(self, products: list[dict[str, str]]):
        # мб можно было бы эту проверку вынести через отдельный базовый метод
        # wait_for_elements_count <- который бы проверял expect(locator).to_have_count(count, timeout=timeout)
        self.wait_for_element_visible(self.product_cart.product_card.get_locator().first) 

        expected_count = len(products)
        total_produtcts_in_carts = self.product_cart.get_total_products()

        self.check_equal(total_produtcts_in_carts, expected_count)

        for product in products:
            self.should_contain_product(
                product_name=product["product_name"],
                price=product["product_price"]
            )

    def create_order(self):
        self.finish_button.should_be_visible()
        self.finish_button.click()

    def check_created_order(self):
        self.check_url("checkout-complete.html")
        self.complete_header.should_be_visible()

    def check_error_message(self, text: str):
        self.error_header.should_be_visible()
        self.error_header.should_have_text(text)
    