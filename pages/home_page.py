from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[name='q'], input[name='term'], input[placeholder*='earch' i]")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit'], form button")
    LOGIN_LINK = (By.CSS_SELECTOR, "a[href='/login']")
    CART_LINK = (By.CSS_SELECTOR, "a[href='/cart']")
    MODAL_CLOSE = (By.CSS_SELECTOR, "#js--home-modal-overlay ~ * .js--popup-modal__close-btn, .js--popup-modal__close-btn")
    MODAL_OVERLAY = (By.ID, "js--home-modal-overlay")

    def search(self, query: str) -> None:
        self.dismiss_modal()
        self.type_text(self.SEARCH_INPUT, query)
        self.click(self.SEARCH_BUTTON)

    def open_login(self) -> None:
        self.click(self.LOGIN_LINK)

    def open_cart(self) -> None:
        self.click(self.CART_LINK)

    def dismiss_modal(self) -> None:
        for element in self.driver.find_elements(*self.MODAL_CLOSE):
            if element.is_displayed() and element.is_enabled():
                element.click()
                return
        for overlay in self.driver.find_elements(*self.MODAL_OVERLAY):
            if overlay.is_displayed():
                self.driver.execute_script(
                    "arguments[0].style.display = 'none';", overlay
                )
