# Data-Driven Testing. Using Pytest parametrization to loop through multiple scenarios cleanly.

import pytest

# Pytest runs the test below once for every row here.
@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("wrong_user", "secret_sauce", "Username and password do not match"),
        ("standard_user", "wrong_password", "Username and password do not match"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
    ]
)
def test_invalid_login_scenarios(page, username, password, expected_error):
    """
    LABEL: Data-Driven UI Testing (Parametrization)
    PURPOSE: Efficiently tests multiple edge-case failure inputs using a single test block.
    """
    page.goto("https://www.saucedemo.com/")
    
    page.locator("[data-test='username']").fill(username)
    page.locator("[data-test='password']").fill(password)
    page.locator("[data-test='login-button']").click()
    
    error_element = page.locator("[data-test='error']")
    assert error_element.is_visible()
    assert expected_error in error_element.text_content()