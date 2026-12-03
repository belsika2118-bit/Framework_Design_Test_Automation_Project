
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):

    EMAIL = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-btn")
    RESULT = (By.ID, "login-message")
    TASK_SECTION = (By.ID, "task-section")

    def login(self, email, password):
        self.enter_text(self.EMAIL, email)
        self.enter_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self):
        return self.get_text(self.RESULT)

    def is_task_section_visible(self):
        return self.find(self.TASK_SECTION).is_displayed()
