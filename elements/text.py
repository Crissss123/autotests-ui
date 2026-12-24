from elements.base_element import BaseElement
from playwright.sync_api import Locator, expect
import allure
from tools.logger import get_logger

logger = get_logger("TEXT")

class Text(BaseElement):
    @property
    def type_of(self) -> str:
        return "text"

    def get_locator(self, nth:int = 0, **kwards) -> Locator:
        return super().get_locator(nth, **kwards)

    def fill(self, value: str, nth: int = 0, **kwards):
        step = f'Fill {self.type_of} "{self.name}" to value "{value}"'
        with allure.step(step):
            locator = self.get_locator(nth, **kwards)
            logger.info(step)
            locator.fill(value)

