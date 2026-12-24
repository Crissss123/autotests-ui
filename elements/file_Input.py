from elements.base_element import BaseElement
from playwright.sync_api import  expect,Locator
import allure
from tools.logger import get_logger

logger = get_logger("FILE_INPUT")

class FileInput(BaseElement):
    @property
    def type_of(self) -> str:  # Переопределяем свойство type_of
        return "file input"

    def get_locator(self,nth:int = 0, **kwargs) -> Locator:
        return super().get_locator(nth, **kwargs)

    def set_input_files(self, file: str,nth:int = 0, **kwargs):
        step = f'Set file "{file}" to the {self.type_of} "{self.name}"'
        locator = self.get_locator(nth, **kwargs)
        with allure.step(step):
            logger.info(step)
            locator.set_input_files(file)