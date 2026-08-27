from pytest_bdd import scenarios

from step_definitions.cart_steps import *
from step_definitions.checkout_steps import *
from step_definitions.login_steps import *
from step_definitions.product_details_steps import *
from step_definitions.product_search_steps import *


scenarios("../features/login.feature")
scenarios("../features/product_search.feature")
scenarios("../features/product_details.feature")
scenarios("../features/add_to_cart.feature")
scenarios("../features/checkout.feature")
