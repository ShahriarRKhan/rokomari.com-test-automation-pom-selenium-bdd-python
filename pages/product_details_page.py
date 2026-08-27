from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductDetailsPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "h1")
    BRAND_LINK = (By.XPATH, "//*[contains(normalize-space(), 'Brand:')]/a")
    PRICE = (By.XPATH, "//*[contains(normalize-space(), 'TK.')]")
    STOCK = (By.XPATH, "//*[contains(translate(normalize-space(), 'IN STOCK', 'in stock'), 'in stock') or contains(translate(normalize-space(), 'OUT OF STOCK', 'out of stock'), 'out of stock')]")
    ADD_TO_CART = (By.XPATH, "//*[self::button or self::a][contains(normalize-space(), 'Add to Cart')]")
    BUY_NOW = (By.XPATH, "//*[self::button or self::a][contains(normalize-space(), 'Buy Now')]")
    PRODUCT_IMAGE = (By.CSS_SELECTOR, "img[alt*='Motorola' i], img[alt*='Charis' i], main img")

    def title(self) -> str:
        return self.text(self.TITLE)

    def brand(self) -> str:
        return self.text(self.BRAND_LINK)

    def has_stock_status(self) -> bool:
        return self.visible(self.STOCK)

    def add_to_cart(self) -> None:
        self.click(self.ADD_TO_CART)

    def buy_now_url(self) -> str:
        return self.wait_for(self.BUY_NOW).get_attribute("href") or ""
