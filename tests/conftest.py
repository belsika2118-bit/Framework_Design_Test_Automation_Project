import pytest
from selenium import webdriver
from config.settings import BASE_URL, PASSWORD, USERNAME
from pages.login_page import LoginPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(BASE_URL)

    yield driver

    driver.quit()


@pytest.fixture
def logged_in_driver(driver):
    login_page = LoginPage(driver)
    login_page.login(USERNAME, PASSWORD)
    assert login_page.is_task_section_visible(), "Login did not display the task dashboard"

    return driver