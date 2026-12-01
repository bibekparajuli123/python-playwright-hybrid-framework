import pytest
from pages.login_page import LoginPage

@pytest.fixture
def logged_in_page(page):
    """
    This fixture automatically logs in before the test starts.
    Instead of asking for 'page' in your test, you ask for 'logged_in_page'.
    """
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")
    
    # Verify login worked before handing it to the test
    login_page.verify_login_success()
    
    # Hand the logged-in page to the test
    yield page