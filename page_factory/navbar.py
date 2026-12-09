from page_factory.component import Component


class Navbar(Component):
    @property
    def type_of(self) -> str:
        return "nav"
    