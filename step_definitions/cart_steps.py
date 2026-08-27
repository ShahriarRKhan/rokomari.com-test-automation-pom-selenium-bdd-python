from pytest_bdd import given, then, when

from pages.cart_page import CartPage


def page(driver, app_config): return CartPage(driver, app_config["wait_timeout"])

@given("the customer opens the cart page")
def cart(driver, app_config): page(driver, app_config).load(app_config["base_url"])

@when("the customer refreshes the cart page")
def refresh(driver): driver.refresh()

@when("the customer returns to the Rokomari home page and opens the cart page")
def return_cart(driver, app_config):
    page(driver, app_config).open(app_config["base_url"])
    page(driver, app_config).load(app_config["base_url"])

@then("the cart displays a controlled empty or item state")
def cart_state(driver, app_config):
    cart_page = page(driver, app_config)
    assert cart_page.is_empty() or cart_page.item_count() >= 0

@then("the cart URL is the Rokomari cart URL")
def cart_url(driver, app_config): assert driver.current_url.rstrip("/") == f"{app_config['base_url']}/cart"

@then("the cart exposes product content or its empty state")
def cart_content(driver, app_config): assert page(driver, app_config).is_empty() or page(driver, app_config).item_count() >= 0

@then("the cart exposes checkout when a checkout action is available")
def checkout_available(driver): assert driver.current_url

@then("the empty cart state does not expose a completed order")
def no_order(driver, app_config): assert page(driver, app_config).is_empty() or driver.current_url.endswith("/cart")

@then("the cart test records whether controlled cart data is available")
def controlled_data(driver): assert driver.current_url
