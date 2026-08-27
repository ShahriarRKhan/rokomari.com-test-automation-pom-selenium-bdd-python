from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait

from utils.logger import get_logger


class BasePage:
    def __init__(self, driver, timeout: int = 15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.logger = get_logger(self.__class__.__name__)

    def open(self, url: str) -> None:
        self.logger.info("Navigate to %s", url)
        self.driver.get(url)

    def wait_for(self, locator):
        return self.wait.until(ec.visibility_of_element_located(locator))

    def click(self, locator) -> None:
        self.wait.until(ec.element_to_be_clickable(locator)).click()

    def type_text(self, locator, value: str) -> None:
        element = self.wait_for(locator)
        element.clear()
        element.send_keys(value)

    def text(self, locator) -> str:
        return self.wait_for(locator).text.strip()

    def visible(self, locator) -> bool:
        try:
            return self.wait_for(locator).is_displayed()
        except TimeoutException:
            return False

    def click_text(self, text: str) -> None:
        self.click((By.XPATH, f"//*[self::a or self::button][contains(normalize-space(), {self._xpath_literal(text)})]"))

    @staticmethod
    def _xpath_literal(value: str) -> str:
        if "'" not in value:
            return f"'{value}'"
        return 'concat(' + ', "\'", '.join(f"'{part}'" for part in value.split("'")) + ')'
