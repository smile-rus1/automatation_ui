import pytest

from settings import settings


@pytest.fixture(scope="function")
def login_data():
    return {
        "login": settings.login,
        "password": settings.password,
        "incorrect_password": settings.incorrect_password,
        "locked_user": settings.locked_user
    }


@pytest.fixture(scope="function")
def user_data():
    return {"first_name": "valera", "last_name": "valerievich", "postal_code": "12345"}
