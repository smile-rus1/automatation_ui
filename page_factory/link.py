import allure

from page_factory.component import Component


class Link(Component):
    @property
    def type_of(self) -> str:
        return "link"

    def hover(self, **kwargs) -> None:
        with allure.step(f'Наведение на элемент {self.type_of} с именем "{self.name}"'):
            locator = self.get_locator(**kwargs)
            locator.hover()
    