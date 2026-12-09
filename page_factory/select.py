import allure

from page_factory.component import Component


class Select(Component):
    @property
    def type_of(self) -> str:
        return "select"

    def select_option(self, value: str, **kwargs) -> None:
        with allure.step(
            f"Выбор значения в элементе '{self.type_of}' '{value}' в элементе {self.name}"
        ):
            self.get_locator(**kwargs).select_option(value=value)
