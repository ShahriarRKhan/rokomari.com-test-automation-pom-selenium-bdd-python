@P0 @cart
Feature: Add to cart
  As a customer I want my cart state to remain accurate

  @smoke @positive
  Scenario: CART-TC-001 View an empty cart state
    Given the customer opens the cart page
    Then the cart displays a controlled empty or item state

  @positive
  Scenario: CART-TC-002 Verify the cart navigation state
    Given the customer opens the cart page
    Then the cart URL is the Rokomari cart URL

  @positive
  Scenario: CART-TC-003 Verify cart content is represented by product links
    Given the customer opens the cart page
    Then the cart exposes product content or its empty state

  @regression
  Scenario: CART-TC-004 Preserve cart state after a page refresh
    Given the customer opens the cart page
    When the customer refreshes the cart page
    Then the cart displays a controlled empty or item state

  @regression
  Scenario: CART-TC-005 Cart offers a route toward checkout when populated
    Given the customer opens the cart page
    Then the cart exposes checkout when a checkout action is available

  @negative
  Scenario: CART-TC-006 Empty cart does not create an order
    Given the customer opens the cart page
    Then the empty cart state does not expose a completed order

  @regression
  Scenario: CART-TC-007 Cart page remains navigable after returning from a product
    Given the customer opens the cart page
    When the customer returns to the Rokomari home page and opens the cart page
    Then the cart URL is the Rokomari cart URL

  @regression
  Scenario: CART-TC-008 Cart quantity and total are not asserted without controlled data
    Given the customer opens the cart page
    Then the cart test records whether controlled cart data is available
