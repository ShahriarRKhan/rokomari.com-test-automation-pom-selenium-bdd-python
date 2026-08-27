from test_data.login_data import LOGIN_CASES
from test_data.product_data import PRODUCT_DATA


def login_case(case_name: str) -> dict:
    return LOGIN_CASES[case_name]


def product_data() -> dict:
    return PRODUCT_DATA
