from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class MenPage:

    def __init__(self, driver):

        self.driver = driver
        self.action = ActionChains(driver)

    def hover_men(self):
        men = self.driver.find_element(
            By.XPATH,
            "//a[@id='men']"
        )

        print("TAG =", men.tag_name)
        print("TEXT =", men.text)

        ActionChains(self.driver) \
            .move_to_element(men) \
            .pause(3) \
            .perform()

        print("Hovered on MEN")

    def click_tshirt(self):

        tshirt = WebDriverWait(
            self.driver,
            60
        ).until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//a[contains(@href,'men-tshirt')]"
                )
            )
        )

        tshirt.click()

        print("T-Shirt Clicked")

    def move_mouse_away(self):

        body = self.driver.find_element(
            By.TAG_NAME,
            "body"
        )

        self.action.move_to_element_with_offset(
            body,
            10,
            10
        ).perform()

        print("Mouse moved away")

    def take_screenshot(self, file_name):

        self.driver.save_screenshot(
            file_name
        )