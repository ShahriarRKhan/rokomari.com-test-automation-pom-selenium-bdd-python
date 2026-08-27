@P0 @login
Feature: Account authentication
  As a customer I want to authenticate securely

  @smoke @positive
  Scenario: LOGIN-TC-001 Successful login with valid credentials
    Given the customer opens the Rokomari login page
    When the customer submits valid credentials
    Then the authentication flow is accepted or the account home state is shown

  @negative
  Scenario: LOGIN-TC-002 Login with an invalid phone number
    Given the customer opens the Rokomari login page
    When the customer submits the invalid username credentials
    Then an authentication validation state is shown

  @negative
  Scenario: LOGIN-TC-003 Login with an invalid password
    Given the customer opens the Rokomari login page
    When the customer submits the invalid password credentials
    Then an authentication validation state is shown

  @negative
  Scenario: LOGIN-TC-004 Login with both credentials invalid
    Given the customer opens the Rokomari login page
    When the customer submits both invalid credentials
    Then an authentication validation state is shown

  @negative
  Scenario: LOGIN-TC-005 Login with empty credentials
    Given the customer opens the Rokomari login page
    When the customer submits empty credentials
    Then an authentication validation state is shown

  @negative
  Scenario: LOGIN-TC-006 Login with an empty password
    Given the customer opens the Rokomari login page
    When the customer submits an empty password
    Then an authentication validation state is shown

  @negative
  Scenario: LOGIN-TC-007 Login with an invalid phone format
    Given the customer opens the Rokomari login page
    When the customer submits an invalid phone format
    Then an authentication validation state is shown

  @regression
  Scenario: LOGIN-TC-008 Login page exposes supported authentication options
    Given the customer opens the Rokomari login page
    Then the login page exposes its authentication surface
