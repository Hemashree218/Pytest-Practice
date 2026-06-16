from selenium import webdriver
from selenium.webdriver.common.by import By
class BasePage:
    def __init__(self, driver):
        self.driver = driver
    def click_element(self, locator):
        self.driver.find_element("id", locator).click()
    def send_value(self, locator, value):
        self.driver.find_element("id", locator).send_keys(value)