import allure
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from settings import settings


@allure.feature("Авторизация")
class TestAuth:
    @allure.story("Авторизация")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.auth
    @pytest.mark.regression
    def test_login(
        self, login_page: LoginPage, inventory_page: InventoryPage, login_data: dict
    ):
        login_page.visit(settings.url)
        login_page.login(login=login_data["login"], password=login_data["password"])

        inventory_page.check_inventory_page()
        inventory_page.check_products()

    @allure.story("Авторизация с неправильным паролем")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.auth
    @pytest.mark.regression
    def test_login_with_incorrect_password(self, login_page: LoginPage, login_data: dict):
        login_page.visit(settings.url)
        login_page.login(login=login_data["login"], password=login_data["incorrect_password"])

        login_page.check_unsuccesfull_login("Epic sadface: Username and password do not match any user in this service")

    @allure.story("Авторизация заблокированным пользователем")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.auth
    @pytest.mark.regression
    def test_login_locked_user(self, login_page: LoginPage, login_data: dict):
        login_page.visit(settings.url)
        login_page.login(login=login_data["locked_user"], password=login_data["password"])

        login_page.check_unsuccesfull_login("Epic sadface: Sorry, this user has been locked out.")
