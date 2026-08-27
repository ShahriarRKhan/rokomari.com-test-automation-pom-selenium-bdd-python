@P0 @checkout
Feature: Checkout initiation
  As a customer I want to review checkout requirements safely

  @smoke @positive
  Scenario: CHECKOUT-TC-001 Product Buy Now reaches the shipping boundary
    Given the customer opens the configured product details page
    Then the Buy Now action points to a shipping or checkout boundary

  @positive
  Scenario: CHECKOUT-TC-002 Checkout boundary loads without payment submission
    Given the customer opens the configured product details page
    When the customer opens the Buy Now boundary
    Then the checkout boundary loads without submitting payment

  @regression
  Scenario: CHECKOUT-TC-003 Shipping boundary exposes customer information inputs
    Given the customer opens the configured product details page
    When the customer opens the Buy Now boundary
    Then the shipping boundary exposes customer information inputs or a login requirement

  @regression
  Scenario: CHECKOUT-TC-004 Shipping boundary exposes payment information
    Given the customer opens the configured product details page
    When the customer opens the Buy Now boundary
    Then the shipping boundary exposes payment options or a documented authentication boundary

  @negative
  Scenario: CHECKOUT-TC-005 Checkout does not use real payment credentials
    Given the customer opens the configured product details page
    Then the test data contains no payment credential

  @negative
  Scenario: CHECKOUT-TC-006 Checkout does not submit a real order
    Given the customer opens the configured product details page
    Then the checkout coverage stops before order submission

  @regression
  Scenario: CHECKOUT-TC-007 Checkout entry point remains linked from product details
    Given the customer opens the configured product details page
    Then the product page exposes a checkout entry point

  @regression
  Scenario: CHECKOUT-TC-008 Checkout limitation is explicit for production
    Given the customer opens the configured product details page
    Then the checkout boundary is documented as non-transactional
