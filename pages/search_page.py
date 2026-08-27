from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class SearchPage(BasePage):
    RESULT_LINKS = (By.CSS_SELECTOR, "a[href*='/book/'], a[href*='/product/'], a[href*='/electronics/']")
    RESULT_SUMMARY = (By.XPATH, "//*[contains(normalize-space(), 'Showing') and contains(normalize-space(), 'items')]")
    EMPTY_STATE = (By.XPATH, "//*[contains(translate(normalize-space(), 'NORESULTS', 'noresults'), 'no result') or contains(translate(normalize-space(), 'NOTFOUND', 'notfound'), 'not found')]")

    def result_count(self) -> int:
        return len(self.driver.find_elements(*self.RESULT_LINKS))

    def has_results(self) -> bool:
        return bool(self.wait.until(lambda driver: driver.find_elements(*self.RESULT_LINKS)))

    def result_summary(self) -> str:
        return self.text(self.RESULT_SUMMARY)

    def open_result_containing(self, product_name: str) -> None:
        locator = (By.XPATH, f"//a[contains(normalize-space(), {self._xpath_literal(product_name)})]")
        self.click(locator)
