import pytest
from pages.login_page import LoginPage
import config 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_login_ui_elements(driver):
    """TC-12: Verify Login Page UI Elements"""
    login_page = LoginPage(driver)
    login_page.go_to_login_page()
    assert login_page.find_element(login_page.INPUT_EMAIL).is_displayed()
    assert login_page.find_element(login_page.BTN_LOGIN).is_displayed()

def test_login_empty_fields_error(driver):
    """TC-13: Verify Client-side Validation (Empty Fields)"""
    login_page = LoginPage(driver)
    login_page.go_to_login_page()
    login_page.click(login_page.BTN_LOGIN)
    error_text = login_page.get_error_message()
    assert "必須項目" in error_text

def test_login_failure_invalid_credentials(driver):
    """TC-15: Verify Login Failure"""
    login_page = LoginPage(driver)
    login_page.go_to_login_page()
    login_page.login("invalid@warex.ai", "wrongpass")
    assert "login" in driver.current_url, "User should remain on login page"

def test_login_success(driver):
    """TC-16: Verify Login Success (Happy Path)"""
    if not config.VALID_EMAIL or not config.VALID_PASSWORD:
        pytest.skip("Skipping login test: Credentials not found in .env file.")
    login_page = LoginPage(driver)
    login_page.go_to_login_page()
    login_page.login(config.VALID_EMAIL, config.VALID_PASSWORD)
    WebDriverWait(driver, 10).until(EC.url_contains("workspace"))
    assert "workspace" in driver.current_url