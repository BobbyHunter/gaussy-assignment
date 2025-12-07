from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class SignupModal(BasePage):
    INPUT_EMAIL = (By.ID, "email")
    BTN_REGISTER = (By.CSS_SELECTOR, "button.btn-register")
    LINK_TO_LOGIN = (By.CSS_SELECTOR, "a.link-login")

    def is_form_visible(self):
        return self.find_element(self.INPUT_EMAIL).is_displayed()

    def is_register_button_enabled(self):
        btn = self.find_element(self.BTN_REGISTER)
        return btn.is_enabled() and "bg-disabled" not in btn.get_attribute("class")

    def switch_to_login(self):
        self.click(self.LINK_TO_LOGIN)