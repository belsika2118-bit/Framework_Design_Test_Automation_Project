
import pytest
from pages.login_page import LoginPage

@pytest.mark.smoke
def test_valid_login(driver):
    login = LoginPage(driver)
    login.login("admin", "admin123")

    assert login.is_task_section_visible()

@pytest.mark.parametrize(
    "username,password",
    [
        ("wrong", "wrong123"),
        ("admin", "wrong123"),
        ("", ""),
    ]
)
@pytest.mark.regression
def test_invalid_login(driver, username, password):
    login = LoginPage(driver)
    login.login(username, password)

    assert login.get_error_message() == "Invalid username or password"
