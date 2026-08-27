@P0 @product_details
Feature: Product details
  As a customer I want accurate product information

  @smoke @positive
  Scenario: DETAILS-TC-001 Open a valid product details page
    Given the customer opens the configured product details page
    Then the product title is displayed

  @positive
  Scenario: DETAILS-TC-002 Verify the product title
    Given the customer opens the configured product details page
    Then the product title matches the configured product

  @positive
  Scenario: DETAILS-TC-003 Verify the product price presentation
    Given the customer opens the configured product details page
    Then the product page presents a price

  @positive
  Scenario: DETAILS-TC-004 Verify product availability status
    Given the customer opens the configured product details page
    Then the product page presents an availability status

  @positive
  Scenario: DETAILS-TC-005 Verify brand information
    Given the customer opens the configured product details page
    Then the product brand matches the configured brand

  @positive
  Scenario: DETAILS-TC-006 Verify product presentation image
    Given the customer opens the configured product details page
    Then the product page presents a product image

  @regression
  Scenario: DETAILS-TC-007 Verify product page exposes purchase actions
    Given the customer opens the configured product details page
    Then the product page exposes a buy or cart action

  @regression
  Scenario: DETAILS-TC-008 Verify a Buy Now action is a checkout boundary
    Given the customer opens the configured product details page
    Then the Buy Now action points to a shipping or checkout boundary
