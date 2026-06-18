from selenium import webdriver
import pytest
import time


@pytest.fixture(scope="function")
def get_web_driver():

    driver = webdriver.Chrome()

    driver.maximize_window()

    driver.get("https://www.shoppersstack.com/")

    time.sleep(15)

    driver.implicitly_wait(30)

    yield driver

    time.sleep(5)

    driver.quit()