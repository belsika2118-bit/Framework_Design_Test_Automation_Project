
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class TaskPage(BasePage):

    TASK_INPUT = (By.ID, "task-name")
    ADD_BUTTON = (By.ID, "add-task-btn")
    TASK_LIST = (By.ID, "task-list")
    MESSAGE = (By.ID, "message")

    def add_task(self, task_name):
        self.enter_text(self.TASK_INPUT, task_name)
        self.click(self.ADD_BUTTON)

    def get_message(self):
        return self.get_text(self.MESSAGE)

    def get_tasks(self):
        items = self.driver.find_elements(
            By.CSS_SELECTOR, "#task-list li"
        )
        return [item.text for item in items]
