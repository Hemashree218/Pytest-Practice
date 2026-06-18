from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class LoginPage(BasePage):

    def click_home_login(self):

        login_btn = WebDriverWait(
            self.driver,
            40
        ).until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//button[contains(text(),'Login')]"
                )
            )
        )

        login_btn.click()

    def send_username(self, username):

        email = WebDriverWait(
            self.driver,
            40
        ).until(
            EC.visibility_of_element_located(
                (
                    By.ID,
                    "Email"
                )
            )
        )

        email.clear()
        email.send_keys(username)

    def send_pass(self, password):

        pwd = WebDriverWait(
            self.driver,
            40
        ).until(
            EC.visibility_of_element_located(
                (
                    By.ID,
                    "Password"
                )
            )
        )

        pwd.clear()
        pwd.send_keys(password)

    def click_on_login_button(self):

        login = WebDriverWait(
            self.driver,
            40
        ).until(
            EC.element_to_be_clickable(
                (
                    By.ID,
                    "Login"
                )
            )
        )

        login.click()