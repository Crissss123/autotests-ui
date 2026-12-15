from elements.base_element import BaseElement
from playwright.sync_api import  expect,Locator


class FileInput(BaseElement):
    def get_locator(self,nth:int = 0, **kwargs) -> Locator:
        return super().get_locator(nth, **kwargs)

    def set_input_files(self, file: str,nth:int = 0, **kwargs):
        locator = self.get_locator(nth, **kwargs)
        locator.set_input_files(file)