import re

import allure
from playwright.sync_api import Locator, Page, Response, expect


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def visit(self, url: str) -> Response | None:
        with allure.step(f"Открытие страницы с URL '{url}'"):
            return self.page.goto(url=url, wait_until="networkidle")

    def reload(self, url: str) -> Response | None:
        with allure.step(f"Перезагрузка страницы с URL '{url}'"):
            return self.page.reload(wait_until='domcontentloaded')

    def check_url(self, url: str) -> Response | None:
        with allure.step(f"Проверка URI '{url}' есть в '{self.page.url}'"):
            expect(self.page).to_have_url(re.compile(re.escape(url)))

    def check_equal(self, first: int, second: int) -> bool:
        with allure.step(f"Проверка первое {first} равно второму {second}"):
            assert first == second, "FIRST MUST EQUAL SECOND"

    def check_first_gt_second(self, first: int, second: int) -> bool:
        with allure.step(f"Проверка первое {first} равно второму {second}"):
            assert first > second, "FIRST MUST GREAT SECOND"

    def wait_for_element_visible(
        self,
        locator: Locator,
        timeout: int = 10000,
    ) -> None:
        with allure.step("Ожидание появления элемента"):
            expect(locator).to_be_visible(timeout=timeout)

    