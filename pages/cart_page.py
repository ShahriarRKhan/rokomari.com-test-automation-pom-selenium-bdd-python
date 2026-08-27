from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    EMPTY_MESSAGE = (By.XPATH, "//*[contains(normalize-space(), 'Your Cart is Empty')]")
    CHECKOUT_LINK = (By.XPATH, "//*[self::a or self::button][contains(normalize-space(), 'Checkout') or contains(normalize-space(), 'Proceed')]")
    CART_ITEMS = (By.CSS_SELECTOR, "[class*='cart' i] a[href*='/book/'], [class*='cart' i] a[href*='/product/']")

    def load(self, base_url: str) -> None:
        self.open(f"{base_url}/cart")

    def is_empty(self) -> bool:
        return self.visible(self.EMPTY_MESSAGE)

    def item_count(self) -> int:
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def proceed_to_checkout(self) -> None:
        self.click(self.CHECKOUT_LINK)
