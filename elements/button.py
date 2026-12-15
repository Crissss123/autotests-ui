from elements.base_element import BaseElement
from playwright.sync_api import expect


class Button(BaseElement):
    def check_enabled(self, nth: int = 0, **kwards):
        locator = self.get_locator(nth, **kwards)
        expect(locator).to_be_enabled()

    def check_disabled(self, nth: int = 0, **kwards):
        locator = self.get_locator(**kwards)
        expect(locator).to_be_disabled()