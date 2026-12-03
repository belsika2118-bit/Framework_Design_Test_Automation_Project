
import pytest
from keywords.engine import KeywordEngine
from config.settings import BASE_URL

@pytest.mark.keyword
def test_keyword_login(driver):
    engine = KeywordEngine(driver)

    engine.execute("ENTER_TEXT", "username", "admin")
    engine.execute("ENTER_TEXT", "password", "admin123")
    engine.execute("CLICK", "login-btn")

    assert driver.find_element(
        "id", "task-section"
    ).is_displayed()

@pytest.mark.hybrid
def test_hybrid_task_creation(logged_in_driver):
    from pages.task_page import TaskPage

    task = TaskPage(logged_in_driver)
    task.add_task("Hybrid framework testing")

    assert "Hybrid framework testing" in task.get_tasks()
