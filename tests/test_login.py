import pytest
from pages.login_page import LoginPage

# --- HAPPY PATH ---
def test_valid_login(page):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")
    login_page.verify_login_success()

# --- NEGATIVE PATHS (Data Driven) ---
@pytest.mark.parametrize("username, password, expected_error", [
    ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out."),
    ("standard_user", "wrong_password", "Username and password do not match"),
    ("", "secret_sauce", "Username is required"),
    ("standard_user", "", "Password is required")
])
def test_login_errors(page, username, password, expected_error):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login(username, password)
    login_page.verify_login_error(expected_error)