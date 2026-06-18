from selenium.webdriver.common.by import By


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    def click_element(self, locator):

        self.driver.find_element(
            By.ID,
            locator
        ).click()

    def send_value(self, locator, value):

        self.driver.find_element(
            By.ID,
            locator
        ).send_keys(value)

    def get_web_elemet_list(self, locator):
        web_=self.driver.find_element(
            By.ID,
            locator
        )
        return web_