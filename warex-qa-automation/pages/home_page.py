from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):
    MENU_ABOUT = (By.XPATH, "//button[contains(., 'WareXとは')]")
    LINK_EC_BUFFER = (By.CSS_SELECTOR, "a[href='/lp/ec-buffer/']")
    SIGNUP_LOGIN_BTN = (By.CSS_SELECTOR, "button.header-signup")
    REGION_SLIDES = (By.CSS_SELECTOR, ".swiper-slide")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://warex.ai/"

    def go_to_home(self):
        self.open(self.url)

    def expand_about_menu(self):
        self.click(self.MENU_ABOUT)

    def is_ec_service_link_visible(self):
        return self.find_element(self.LINK_EC_BUFFER).is_displayed()

    def open_signup_login(self):
        self.click(self.SIGNUP_LOGIN_BTN)

    def get_region_slides_count(self):
        slides = self.driver.find_elements(*self.REGION_SLIDES)
        visible_slides = [s for s in slides if s.text.strip() != ""]
        return len(visible_slides)