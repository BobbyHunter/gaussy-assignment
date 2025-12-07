from pages.home_page import HomePage
from pages.signup_modal import SignupModal

def test_signup_modal_elements(driver):
    """TC-08/10: Verify Signup Modal and Button State"""
    home = HomePage(driver)
    signup = SignupModal(driver)
    home.go_to_home()
    home.open_signup_login()
    assert signup.is_form_visible(), "Signup form should be visible"
    assert not signup.is_register_button_enabled(), "Register button should be disabled when empty"

def test_navigate_to_login_page(driver):
    """TC-11: Navigate from Signup Modal to Login Page"""
    home = HomePage(driver)
    signup = SignupModal(driver)
    home.go_to_home()
    home.open_signup_login()
    signup.switch_to_login()
    assert "/login" in driver.current_url or "workspace" in driver.current_url