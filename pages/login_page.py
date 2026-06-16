from selenium.webdriver.common.by import By
from base_page import BasePage

class LoginPage(BasePage):

    def click_home_login(self):
        self.driver.find_element(
            By.XPATH,
            "//button[text()='Login']"
        ).click()

    def send_username(self, username):
        self.send_value("Email", username)

    def send_pass(self, password):
        self.send_value("Password", password)

    def click_on_login_button(self):
        self.click_element("Login")