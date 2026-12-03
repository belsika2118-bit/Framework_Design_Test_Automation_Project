
from selenium.webdriver.common.by import By

class KeywordEngine:

    def __init__(self, driver):
        self.driver = driver

    def execute(self, keyword, locator=None, value=None):
        if keyword == "OPEN":
            self.driver.get(value)

        elif keyword == "ENTER_TEXT":
            self.driver.find_element(By.ID, locator).send_keys(value)

        elif keyword == "CLICK":
            self.driver.find_element(By.ID, locator).click()

        elif keyword == "VERIFY_TEXT":
            actual = self.driver.find_element(
                By.ID, locator
            ).text
            assert value in actual

        else:
            raise ValueError(f"Unknown keyword: {keyword}")
