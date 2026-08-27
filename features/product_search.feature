@P0 @search
Feature: Product search
  As a customer I want to find products by search intent

  @smoke @positive
  Scenario: SEARCH-TC-001 Search for an existing product keyword
    Given the customer is on the Rokomari home page
    When the customer searches for the configured product keyword
    Then relevant search results are displayed

  @positive
  Scenario: SEARCH-TC-002 Search using an exact product name
    Given the customer is on the Rokomari home page
    When the customer searches for the configured exact product name
    Then relevant search results are displayed

  @positive
  Scenario: SEARCH-TC-003 Search using a partial product name
    Given the customer is on the Rokomari home page
    When the customer searches for a partial product name
    Then relevant search results are displayed

  @positive
  Scenario: SEARCH-TC-004 Search using a multiple-word query
    Given the customer is on the Rokomari home page
    When the customer searches for a multiple-word query
    Then relevant search results are displayed

  @negative
  Scenario: SEARCH-TC-005 Search for a nonexistent product
    Given the customer is on the Rokomari home page
    When the customer searches for the configured nonexistent product
    Then the search state is displayed without a test failure from missing inventory

  @negative
  Scenario: SEARCH-TC-006 Search with empty input
    Given the customer is on the Rokomari home page
    When the customer submits an empty search
    Then the search page remains a valid navigable state

  @regression
  Scenario: SEARCH-TC-007 Search with case variation
    Given the customer is on the Rokomari home page
    When the customer searches with a case variation
    Then relevant search results are displayed

  @regression
  Scenario: SEARCH-TC-008 Search result state provides a result summary
    Given the customer searches for the configured product keyword
    Then the search result state provides a result summary or product links
