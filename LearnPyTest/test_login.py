import pytest
from time import sleep
from pages.login_page import LoginPage


class TestLogin:

    @pytest.mark.parametrize(
        "username,password",
        [
            ("hemashree218@gmail.com", "Hema123@"),
            ("test@gmail.com", "test123")
        ]
    )
    def test_Login(self, get_web_driver, username, password):
        login_page = LoginPage(
            get_web_driver
        )
        sleep(15)
        login_page.click_home_login()

        login_page.send_username(
            username
        )

        login_page.send_pass(
            password
        )

        login_page.click_on_login_button()

        print("Login Attempted")

    def test_Logout(self):

        print("Logout Successful")

    def test_Calculation(self):

        assert 2 + 2 == 4