from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    INPUT_EMAIL = (By.CSS_SELECTOR, ".email input")
    INPUT_PASSWORD = (By.CSS_SELECTOR, ".password input")
    BTN_LOGIN = (By.XPATH, "//button[contains(., 'ログイン')]")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".el-form-item__error")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://warex.ai/workspace/login"

    def go_to_login_page(self):
        self.open(self.url)

    def login(self, email, password):
        self.find_element(self.INPUT_EMAIL).clear()
        self.find_element(self.INPUT_EMAIL).send_keys(email)
        
        self.find_element(self.INPUT_PASSWORD).clear()
        self.find_element(self.INPUT_PASSWORD).send_keys(password)
        
        self.click(self.BTN_LOGIN)
        
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)