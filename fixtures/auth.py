import pytest

from pages.login_page import LoginPage
from settings import settings


@pytest.fixture()
def auth_user(login_page: LoginPage, login_data: dict):
    login_page.visit(settings.url)
    login_page.login(login=login_data["login"], password=login_data["password"])

    login_page.check_url("inventory.html")
    
    yield
