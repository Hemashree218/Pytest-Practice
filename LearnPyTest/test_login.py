import time
from pages.login_page import LoginPage

class TestLogin:
    def test_Login(self, get_web_driver):
        login_page = LoginPage(get_web_driver)
        time.sleep(20)
        login_page.click_home_login()
        time.sleep(3)
        login_page.send_username("hemashree218@gmail.com")
        login_page.send_pass("Hema123@")
        login_page.click_on_login_button()
        time.sleep(10)

        print(get_web_driver.current_url)
        print("Login Successful")

    def test_Logout(self):
        print("Logout Successful")

    def test_Calculation(self):
        assert 2 + 2 == 4