import allure
import pytest

from pages.inventory_page import InventoryPage


@allure.feature("Корзина")
@pytest.mark.usefixtures("auth_user")
class TestInventoryProducts:
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.inventory
    @pytest.mark.regression
    @pytest.mark.parametrize(
        "sort_value",
        [
            "az",
            "za", 
            "lohi",
            "hilo"
        ],
        ids=[
            "name_a_to_z", 
            "name_z_to_a", 
            "price_low_to_high", 
            "price_high_to_low"
        ],
    )
    def test_sorting_products(
        self, inventory_page: InventoryPage, sort_value: str
    ):
        original_products = inventory_page.get_products_data()

        inventory_page.sort_products(sort_value)

        inventory_page.should_be_sorted(
            sort_value=sort_value, original_products=original_products
        )
