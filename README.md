# Rokomari Test Automation

## Project Overview
This repository is a risk-based hybrid UI automation framework for the five P0 business flows of Rokomari: authentication, product search, product details, add to cart, and checkout initiation.

## Application Under Test
Rokomari: https://www.rokomari.com/

## Technology Stack
Python, Selenium WebDriver, Cucumber-compatible Gherkin, pytest-bdd, Page Object Model, pytest, data-driven testing, keyword-driven utility methods, pytest-html reporting, structured logging.

## Architecture
`Feature -> Step Definition -> Page Object -> Utility -> WebDriver`

Step definitions describe business behavior. Page Objects own observed Rokomari locators and actions. BasePage centralizes explicit waits and common Selenium operations. Credentials are read from environment variables.

## Project Structure
- `features/`: 40 business-readable Gherkin scenarios, eight per P0 feature.
- `step_definitions/`: pytest-bdd bindings; no raw locators.
- `pages/`: page objects for home, login, search, product details, cart, and checkout boundary.
- `utils/`: configuration, driver, logging, screenshots, and data readers.
- `test_data/`: reusable non-sensitive product data and environment-backed login data.
- `config/`: YAML runtime configuration.
- `tests/`: pytest-bdd scenario loader.
- `reports/`, `screenshots/`, `logs/`: generated artifacts.
- `traceability/`: risk-to-scenario mapping.

## Installation
```powershell
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```
Set `ROKOMARI_USERNAME` and `ROKOMARI_PASSWORD` only in the local `.env` file when an approved test account is available. Never commit `.env`.

## Configuration
`config/config.yaml` controls the base URL, browser, headless mode, explicit wait timeout, page-load timeout, test product, and environment label. `ROKOMARI_BROWSER`, `ROKOMARI_HEADLESS`, and `ROKOMARI_ENVIRONMENT` can override YAML values.

## Test Execution
```powershell
python -m pytest
python -m pytest -m smoke
python -m pytest -m P0
python -m pytest -m login
python -m pytest -m search
python -m pytest -m product_details
python -m pytest -m cart
python -m pytest -m checkout
```

Run one scenario by its generated ID fragment, for example:
```powershell
python -m pytest -k LOGIN-TC-002
```

## Reporting and Diagnostics
The HTML report is written to `reports/test-report.html`. Failed tests capture a timestamped PNG in `screenshots/`. Navigation, major actions, validations, and exceptions are written to `logs/automation.log`. Passwords are never logged.

## Test Scope
Only the five requested P0 areas are automated. No wishlist, reviews, ratings, seller, order history, profile editing, admin, campaign, blog, or unrelated category coverage is included.

## Known Limitations
The current login surface is phone-based and may require a second step or OTP. Successful authentication therefore requires an approved test account and is skipped at the action level when credentials are absent. Product inventory and pricing are live data and can change. Cart mutation scenarios are limited to safe navigation and state checks unless controlled test inventory is supplied. Checkout coverage intentionally stops at the shipping/payment boundary and never submits an order or uses real personal or financial data.

## Live UI Inspection
The implementation was based on the current live pages: `/login`, `/cart`, the configured Motorola product page, and search results for `python`. Observed product actions include `Buy Now` linking to `/shipping/special` and `Add to Cart`.
