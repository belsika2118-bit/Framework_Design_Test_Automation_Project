
import pytest
from pages.task_page import TaskPage

@pytest.mark.parametrize(
    "task_name",
    ["Create report", "Test application", "Prepare documentation"]
)
@pytest.mark.regression
def test_add_task(logged_in_driver, task_name):
    task = TaskPage(logged_in_driver)

    task.add_task(task_name)

    assert task_name in task.get_tasks()
    assert task.get_message() == "Task added successfully"

@pytest.mark.smoke
def test_empty_task_validation(logged_in_driver):
    task = TaskPage(logged_in_driver)

    task.add_task("")

    assert task.get_message() == "Please enter a task"
