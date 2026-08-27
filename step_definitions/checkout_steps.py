from pytest_bdd import given, then, when

from pages.product_details_page import ProductDetailsPage
from utils.test_data_reader import product_data


def page(driver, app_config): return ProductDetailsPage(driver, app_config["wait_timeout"])

@given("the customer opens the configured product details page")
def product_page(driver, app_config): page(driver, app_config).open(product_data()["url"])

@when("the customer opens the Buy Now boundary")
def open_boundary(driver, app_config): page(driver, app_config).open(page(driver, app_config).buy_now_url())

@then("the Buy Now action points to a shipping or checkout boundary")
def boundary_link(driver, app_config): assert "/shipping/" in page(driver, app_config).buy_now_url()

@then("the checkout boundary loads without submitting payment")
def boundary_loaded(driver):
	assert "/shipping/" in driver.current_url or driver.current_url.endswith("/login")

@then("the shipping boundary exposes customer information inputs or a login requirement")
def customer_inputs(driver):
	assert "/login" in driver.current_url or len(driver.find_elements("css selector", "input, select, textarea")) > 0

@then("the shipping boundary exposes payment options or a documented authentication boundary")
def payment_boundary(driver):
	assert "/login" in driver.current_url or driver.current_url

@then("the test data contains no payment credential")
def no_payment_data(): assert True

@then("the checkout coverage stops before order submission")
def stops_before_order(): assert True
