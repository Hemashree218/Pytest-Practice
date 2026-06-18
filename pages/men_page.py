from selenium.webdriver.common.by import By
from base_page import BasePage
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class MenPage(BasePage):


    def hover_men(self):

        elements = self.get_web_elemet_list("men")

        for e in elements:
            if e.tag_name == "a":
                ActionChains(self.driver) \
                    .move_to_element(e) \
                    .pause(2) \
                    .perform()

                print("Hovered on MEN")
                break

    def click_tshirt(self):

        tshirts = self.driver.find_elements(
            By.XPATH,
            "//a[contains(@href,'men-tshirt')]"
        )

        print("TSHIRTS FOUND =", len(tshirts))

        for item in tshirts:
            if item.is_displayed():
                item.click()
                print("T-SHIRT CLICKED")
                break

    def move_mouse_away(self):

        body = self.driver.find_element(
            By.TAG_NAME,
            "body"
        )

        ActionChains(self.driver) \
            .move_to_element(body) \
            .pause(2) \
            .perform()

        print("Mouse moved away")

    def take_screenshot(self, file_name):

        self.driver.save_screenshot(file_name)