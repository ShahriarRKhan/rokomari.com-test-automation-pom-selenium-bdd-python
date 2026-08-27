from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    PHONE_INPUT = (By.XPATH, "//input[@type='tel' or contains(translate(@placeholder, 'PHONEOREMAIL', 'phoneoremail'), 'phone or email') or contains(translate(@name, 'PHONEEMAILMOBILE', 'phoneemailmobile'), 'phone') or contains(translate(@name, 'PHONEEMAILMOBILE', 'phoneemailmobile'), 'mobile')]")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password'], input[name*='password' i]")
    NEXT_BUTTON = (By.XPATH, "//*[self::button or self::input][contains(translate(normalize-space(.), 'NEXTLOGIN', 'nextlogin'), 'next') or contains(translate(normalize-space(.), 'NEXTLOGIN', 'nextlogin'), 'login') or @value='Next']")
    LOGIN_BUTTON = (By.XPATH, "//*[self::button or self::input][translate(normalize-space(.), 'LOGIN', 'login')='login' or @value='Login']")
    LOGIN_HEADING = (By.XPATH, "//*[contains(normalize-space(), 'LOGIN / SIGN UP')]")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".error, .text-danger, [role='alert'], .invalid-feedback")

    def load(self, base_url: str) -> None:
        self.open(f"{base_url}/login")

    def submit_credentials(self, username: str, password: str) -> None:
        self.type_text(self.PHONE_INPUT, username)
        self.click(self.NEXT_BUTTON)
        visible_password = next(
            (element for element in self.driver.find_elements(*self.PASSWORD_INPUT) if element.is_displayed()),
            None,
        )
        if visible_password is not None:
            visible_password.clear()
            visible_password.send_keys(password)
            visible_login = next(
                (element for element in self.driver.find_elements(*self.LOGIN_BUTTON) if element.is_displayed()),
                None,
            )
            if visible_login is not None:
                visible_login.click()

    def has_login_surface(self) -> bool:
        return self.visible(self.LOGIN_HEADING) or self.driver.current_url.endswith("/login")
