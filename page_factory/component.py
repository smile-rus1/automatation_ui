import abc

import allure
from playwright.sync_api import Locator, Page, expect


class Component(abc.ABC):
    def __init__(self, page: Page, locator: str, name: str) -> None:
        self.page = page
        self.locator = locator
        self.name = name

    @property
    @abc.abstractmethod
    def type_of(self) -> str:
        return "component"

    def get_locator(self, **kwargs) -> Locator:
        locator = self.locator.format(**kwargs)
        return self.page.locator(locator)

    def click(self, **kwargs) -> None:
        with allure.step(f"Клик по элементу {self.type_of} с текстом {self.name}"):
            locator = self.get_locator(**kwargs)
            locator.click()

    def should_be_visible(self, **kwargs) -> None:
        with allure.step(f'Проверка элемента {self.type_of} "{self.name}" видимый'):
            locator = self.get_locator(**kwargs)
            expect(locator).to_be_visible()

    def should_not_visible(self, **kwargs) -> None:
        with allure.step(f'Проверка элемента {self.type_of} "{self.name}" невидимый'):
            locator = self.get_locator(**kwargs)
            expect(locator).to_have_count(0)

    def should_have_text(self, text: str, **kwargs) -> None:
        with allure.step(f'Проверка элемента {self.type_of} "{self.name}" имеет текст "{text}"'):
            locator = self.get_locator(**kwargs)
            expect(locator).to_have_text(text)

    def get_text(self, **kwargs) -> str:
        with allure.step(f'Получение у элемента {self.type_of} "{self.name}" внутреннего текста'):
            locator = self.get_locator(**kwargs)
            return locator.inner_text()
