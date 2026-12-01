from playwright.sync_api import expect

def test_inventory_page_shows_products(logged_in_page):
    
    expect(logged_in_page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(logged_in_page.get_by_text("Products")).to_be_visible()
    print("\nInventory page verified successfully!")

def test_add_to_cart(logged_in_page):
    
    logged_in_page.get_by_role("button", name="Add to cart").first.click()
    
    expect(logged_in_page.locator(".shopping_cart_badge")).to_have_text("1")
    print("\nItem added to cart successfully!")

def test_logout_functionality(logged_in_page):
    from pages.login_page import LoginPage
    login_page = LoginPage(logged_in_page)
    
    login_page.logout()
    
    login_page.verify_logged_out()
    print("\nLogged out successfully!")

def test_cart_starts_empty(logged_in_page):
    expect(logged_in_page.locator(".shopping_cart_badge")).to_have_count(0)
    print("\nCart is empty as expected!")