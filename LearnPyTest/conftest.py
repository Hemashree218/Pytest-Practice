from selenium import webdriver
import pytest

@pytest.fixture(scope="function")
def get_web_driver():
    driver = webdriver.Chrome()
    driver.get("https://www.shoppersstack.com/")
    driver.maximize_window()
    driver.implicitly_wait(10)
    print("fixture got called")
    yield driver
    driver.quit()
