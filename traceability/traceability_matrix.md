# P0 Traceability Matrix

| Risk | Feature | Scenario IDs | Automation | Expected business outcome |
|---|---|---|---|---|
| P0 Very High: authentication/security | Login | LOGIN-TC-001 to LOGIN-TC-008 | `step_definitions/login_steps.py` -> `pages/login_page.py` | Authentication accepts valid input and validates invalid input |
| P0 Very High: product discovery | Product Search | SEARCH-TC-001 to SEARCH-TC-008 | `step_definitions/product_search_steps.py` -> `pages/home_page.py`, `pages/search_page.py` | Customers can discover relevant products or receive a stable search state |
| P0 Very High: data correctness | Product Details | DETAILS-TC-001 to DETAILS-TC-008 | `step_definitions/product_details_steps.py` -> `pages/product_details_page.py` | Title, brand, price, availability, image, and purchase actions are accurate |
| P0 Very High: state integrity | Add to Cart | CART-TC-001 to CART-TC-008 | `step_definitions/cart_steps.py` -> `pages/cart_page.py` | Cart navigation and controlled state remain consistent without creating orders |
| P0 Very High: revenue flow | Checkout / Buy Product | CHECKOUT-TC-001 to CHECKOUT-TC-008 | `step_definitions/checkout_steps.py` -> `pages/checkout_page.py`, `pages/product_details_page.py` | Checkout can be initiated and reviewed without a real transaction |

Total: 40 scenarios, eight per feature, maximum ten per feature satisfied.
