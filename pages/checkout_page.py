from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    SHIPPING_PATH = "/shipping/special"
    CUSTOMER_FIELDS = (By.CSS_SELECTOR, "input, select, textarea")
    PAYMENT_OPTIONS = (By.XPATH, "//*[contains(translate(normalize-space(), 'PAYMENT', 'payment'), 'payment') or contains(translate(normalize-space(), 'CASH ON DELIVERY', 'cash on delivery'), 'cash on delivery')]")

    def is_checkout_boundary(self) -> bool:
        return self.SHIPPING_PATH in self.driver.current_url

    def customer_field_count(self) -> int:
        return len(self.driver.find_elements(*self.CUSTOMER_FIELDS))

    def has_payment_option(self) -> bool:
        return self.visible(self.PAYMENT_OPTIONS)
