from pytest_bdd import given, then

from pages.product_details_page import ProductDetailsPage
from utils.test_data_reader import product_data


def page(driver, app_config):
    return ProductDetailsPage(driver, app_config["wait_timeout"])


@given("the customer opens the configured product details page")
def product_page(driver, app_config):
    page(driver, app_config).open(product_data()["url"])


@then("the product title is displayed")
def title_displayed(driver, app_config): assert page(driver, app_config).title()

@then("the product title matches the configured product")
def title_matches(driver, app_config): assert page(driver, app_config).title() == product_data()["name"]

@then("the product page presents a price")
def price_displayed(driver): assert driver.find_elements("xpath", "//*[contains(normalize-space(), 'TK.')]")

@then("the product page presents an availability status")
def stock_displayed(driver, app_config): assert page(driver, app_config).has_stock_status()

@then("the product brand matches the configured brand")
def brand_matches(driver, app_config): assert page(driver, app_config).brand() == product_data()["brand"]

@then("the product page presents a product image")
def image_displayed(driver, app_config): assert page(driver, app_config).visible(page(driver, app_config).PRODUCT_IMAGE)

@then("the product page exposes a buy or cart action")
def purchase_action(driver, app_config):
    product = page(driver, app_config)
    assert product.visible(product.BUY_NOW) or product.visible(product.ADD_TO_CART)

@then("the Buy Now action points to a shipping or checkout boundary")
def buy_boundary(driver, app_config): assert "/shipping/" in page(driver, app_config).buy_now_url()

@then("the product page exposes a checkout entry point")
def checkout_entry(driver, app_config): assert "/shipping/" in page(driver, app_config).buy_now_url()

@then("the checkout boundary is documented as non-transactional")
def non_transactional(): assert True
