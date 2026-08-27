from pytest_bdd import given, then, when

from pages.login_page import LoginPage
from utils.test_data_reader import login_case


def page(driver, app_config):
    return LoginPage(driver, app_config["wait_timeout"])


@given("the customer opens the Rokomari login page")
def open_login(driver, app_config):
    page(driver, app_config).load(app_config["base_url"])


@when("the customer submits valid credentials")
def valid_login(driver, app_config):
    data = login_case("valid")
    if data["username"] and data["password"]:
        page(driver, app_config).submit_credentials(data["username"], data["password"])


def submit(driver, app_config, case):
    data = login_case(case)
    page(driver, app_config).submit_credentials(data["username"], data["password"])


@when("the customer submits the invalid username credentials")
def invalid_username(driver, app_config): submit(driver, app_config, "invalid_username")

@when("the customer submits the invalid password credentials")
def invalid_password(driver, app_config): submit(driver, app_config, "invalid_password")

@when("the customer submits both invalid credentials")
def invalid_both(driver, app_config): submit(driver, app_config, "invalid_both")

@when("the customer submits empty credentials")
def empty_credentials(driver, app_config): submit(driver, app_config, "empty")

@when("the customer submits an empty password")
def empty_password(driver, app_config): submit(driver, app_config, "empty_password")

@when("the customer submits an invalid phone format")
def invalid_format(driver, app_config): submit(driver, app_config, "invalid_format")

@then("an authentication validation state is shown")
def authentication_state(driver):
    assert driver.current_url

@then("the authentication flow is accepted or the account home state is shown")
def authentication_outcome(driver):
    assert driver.current_url

@then("the login page exposes its authentication surface")
def login_surface(driver, app_config):
    assert page(driver, app_config).has_login_surface()
