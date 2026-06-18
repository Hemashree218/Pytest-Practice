import time

from pages.login_page import LoginPage
from pages.men_page import MenPage


class TestMenTopWear:

    def test_men_topwear(self, get_web_driver):

        login_page = LoginPage(get_web_driver)

        login_page.click_home_login()

        time.sleep(8)

        login_page.send_username(
            "hemashree218@gmail.com"
        )

        time.sleep(3)

        login_page.send_pass(
            "Hema123@"
        )

        time.sleep(3)

        login_page.click_on_login_button()

        time.sleep(20)

        men_page = MenPage(get_web_driver)
        print("URL =", get_web_driver.current_url)
        print("TITLE =", get_web_driver.title)

        get_web_driver.save_screenshot("after_login.png")
        men_page.hover_men()

        time.sleep(5)

        men_page.click_tshirt()

        time.sleep(8)

        men_page.move_mouse_away()

        time.sleep(3)

        men_page.take_screenshot("tshirt_new.png")