from pages.home_page import HomePage

def test_verify_header_navigation(driver):
    """TC-02: Verify 'About' dropdown menu expansion"""
    home = HomePage(driver)
    home.go_to_home()
    home.expand_about_menu()
    assert home.is_ec_service_link_visible(), "Sub-menu link should be visible"

def test_verify_region_slider(driver):
    """TC-04: Verify Region Carousel functionality"""
    home = HomePage(driver)
    home.go_to_home()
    count = home.get_region_slides_count()
    assert count > 5, "Should verify distinct warehouse regions are displayed"

def test_verify_signup_button_attributes(driver):
    """TC-05: Verify Header Signup Button text"""
    home = HomePage(driver)
    home.go_to_home()
    btn_text = home.get_text(home.SIGNUP_LOGIN_BTN)
    assert "無料登録" in btn_text