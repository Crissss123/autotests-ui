from playwright.sync_api import Locator, expect

from elements.base_element import BaseElement


class TextArea(BaseElement):
    def get_locator(self, **kwards) -> Locator:
        return super().get_locator(**kwards).locator('textarea').first

    def fill(self, value: str, **kwards):
        locator = self.get_locator(**kwards)
        locator.fill(value)

    def check_have_value(self, value, **kwards):
        locator = self.get_locator(**kwards)
        expect(locator).to_have_value(value)
