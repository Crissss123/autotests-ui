from elements.base_element import BaseElement
from playwright.sync_api import Locator, expect


class Text(BaseElement):
    def get_locator(self, nth:int = 0, **kwards) -> Locator:
        return super().get_locator(nth, **kwards)

    def fill(self, value: str, nth: int = 0, **kwards):
        locator = self.get_locator(nth, **kwards)
        locator.fill(value)

