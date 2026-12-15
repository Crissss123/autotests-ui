from playwright.sync_api import Locator, expect

from elements.base_element import BaseElement


class TextArea(BaseElement):
    def get_locator(self, nth:int = 0, **kwards) -> Locator:
        return super().get_locator(nth, **kwards).locator('textarea').first

    def fill(self, value: str, nth:int = 0,**kwards):
        locator = self.get_locator(nth, **kwards)
        locator.fill(value)

    def check_have_value(self, value, nth:int = 0,**kwards):
        locator = self.get_locator(nth, **kwards)
        expect(locator).to_have_value(value)
