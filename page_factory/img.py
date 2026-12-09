import allure
from playwright.sync_api import expect

from page_factory.component import Component


class Img(Component):
    @property
    def type_of(self) -> str:
        return "img"

    def should_have_img(self, **kwargs) -> None:
        with allure.step(f"Проверка изображения '{self.name}'"):
            locator = self.get_locator(**kwargs)

            expect(locator).to_be_visible()
            expect(locator).not_to_have_attribute("src", "")
            expect(locator).not_to_have_attribute("alt", "")

            expect(locator).to_have_js_property("complete", True)
            assert locator.evaluate("(img) => img.naturalWidth > 0")

