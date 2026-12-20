from elements.base_element import BaseElement
from playwright.sync_api import Locator, expect
import allure

class Text(BaseElement):
    @property
    def type_of(self) -> str:
        return "text"

    def get_locator(self, nth:int = 0, **kwards) -> Locator:
        return super().get_locator(nth, **kwards)

    def fill(self, value: str, nth: int = 0, **kwards):
        with allure.step(f'Fill {self.type_of} "{self.name}" to value "{value}"'):
            locator = self.get_locator(nth, **kwards)
            locator.fill(value)

