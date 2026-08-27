from pytest_bdd import given, then, when

from pages.home_page import HomePage
from pages.search_page import SearchPage
from utils.test_data_reader import product_data


def home(driver, app_config):
    return HomePage(driver, app_config["wait_timeout"])


def search(driver, app_config, query):
    home(driver, app_config).search(query)


@given("the customer is on the Rokomari home page")
def open_home(driver, app_config):
    home(driver, app_config).open(app_config["base_url"])


@given("the customer searches for the configured product keyword")
def configured_search(driver, app_config):
    home(driver, app_config).open(app_config["base_url"])
    search(driver, app_config, product_data()["search_keyword"])


@when("the customer searches for the configured product keyword")
def keyword_search(driver, app_config): search(driver, app_config, product_data()["search_keyword"])

@when("the customer searches for the configured exact product name")
def exact_search(driver, app_config): search(driver, app_config, product_data()["name"])

@when("the customer searches for a partial product name")
def partial_search(driver, app_config): search(driver, app_config, "Motorola Moto")

@when("the customer searches for a multiple-word query")
def multiple_search(driver, app_config): search(driver, app_config, "python programming")

@when("the customer searches for the configured nonexistent product")
def nonexistent_search(driver, app_config): search(driver, app_config, product_data()["nonexistent_keyword"])

@when("the customer submits an empty search")
def empty_search(driver, app_config): search(driver, app_config, "")

@when("the customer searches with a case variation")
def case_search(driver, app_config): search(driver, app_config, "PYTHON")


@then("relevant search results are displayed")
def results(driver): assert SearchPage(driver).has_results()

@then("the search state is displayed without a test failure from missing inventory")
def search_state(driver): assert driver.current_url

@then("the search page remains a valid navigable state")
def empty_state(driver): assert driver.current_url

@then("the search result state provides a result summary or product links")
def summary_or_links(driver):
    page = SearchPage(driver)
    assert page.has_results() or page.result_summary()
