import os


LOGIN_CASES = {
    "valid": {"username": os.getenv("ROKOMARI_USERNAME", ""), "password": os.getenv("ROKOMARI_PASSWORD", "")},
    "invalid_username": {"username": "01700000000", "password": "InvalidPassword!"},
    "invalid_password": {"username": os.getenv("ROKOMARI_USERNAME", ""), "password": "InvalidPassword!"},
    "invalid_both": {"username": "01700000000", "password": "InvalidPassword!"},
    "empty": {"username": "", "password": ""},
    "empty_password": {"username": os.getenv("ROKOMARI_USERNAME", ""), "password": ""},
    "invalid_format": {"username": "not-a-phone", "password": "InvalidPassword!"},
}
