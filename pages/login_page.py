from playwright.sync_api import Page

from page_factory.button import Button
from page_factory.h import h
from page_factory.input import Input
from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.login_input = Input(page, locator='[data-test="username"]', name="Username")
        self.password_input = Input(page, locator='[data-test="password"]', name="Password")
        self.button_login = Button(page, locator='[data-test="login-button"]', name="Login")

        self.header_error = h(page, locator="[data-test='error']", name="h3 error")

    def login(self, login: str, password: str) -> None:
        self.login_input.fill(login, validate_value=login)
        self.password_input.fill(password, validate_value=password)
        self.button_login.click()

    def check_unsuccesfull_login(self, error_msg: str):
        self.header_error.should_be_visible()
        self.header_error.should_have_text(error_msg)
    