# UI Functional Testing. Happy Path testing (Successful Login, adding to the cart) and UI element verification.
# Negative Testing. Deliberatley feeding bad data to ensure site handles errors without crashing (e.g. Locked out user, Too many items in cart)

def test_saucedemo_login(page):
    """Verify that a standard user can successfully log into SauceDemo."""
    page.goto("https://www.saucedemo.com/")
    page.locator("[data-test='username']").fill("standard_user")
    page.locator("[data-test='password']").fill("secret_sauce")
    page.locator("[data-test='login-button']").click()
    
    assert "inventory.html" in page.url

def test_locked_out_user_errors(page):
    """Verify that a locked out user sees a proper error message."""
    page.goto("https://www.saucedemo.com/")
    page.locator("[data-test='username']").fill("locked_out_user")
    page.locator("[data-test='password']").fill("secret_sauce")
    page.locator("[data-test='login-button']").click()
    
    error_element = page.locator("[data-test='error']")
    assert error_element.is_visible()
    assert "Sorry, this user has been locked out" in error_element.text_content()

def test_add_item_to_cart(page):
    """Verify that adding an item updates the shopping cart badge to 1."""
    
    page.goto("https://www.saucedemo.com/")
    page.locator("[data-test='username']").fill("standard_user")
    page.locator("[data-test='password']").fill("secret_sauce")
    page.locator("[data-test='login-button']").click()
    
    print("Adding backpack to cart...")
    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
    
    cart_badge = page.locator(".shopping_cart_badge")
    
    # Change number of items to '99' for example of a negative test
    assert cart_badge.is_visible()
    assert cart_badge.text_content() == "1"
    print("Success! Cart updated perfectly.")