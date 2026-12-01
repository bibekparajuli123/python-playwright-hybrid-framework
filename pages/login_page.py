from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        
        self.username_input = page.get_by_placeholder("Username")
        self.password_input = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.error_message = page.locator("[data-test='error']")
        self.menu_button = page.get_by_role("button", name="Open Menu")
        self.logout_link = page.get_by_text("Logout")
        self.cart_icon = page.locator(".shopping_cart_link")

    
    def navigate(self):
        self.page.goto("https://www.saucedemo.com/")

    def login(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    
    def verify_login_success(self):
        expect(self.page).to_have_url("https://www.saucedemo.com/inventory.html")

    def verify_login_error(self, expected_error_text):
        expect(self.error_message).to_be_visible()
        expect(self.error_message).to_contain_text(expected_error_text)

    def logout(self):
        self.menu_button.click()
        # Wait for the actual Logout link to be visible and clickable
        self.logout_link.wait_for(state="visible")
        self.logout_link.click()

    def verify_logged_out(self):
        expect(self.page).to_have_url("https://www.saucedemo.com/")
        expect(self.login_button).to_be_visible()