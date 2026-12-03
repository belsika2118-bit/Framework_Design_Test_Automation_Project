
from behave import given, when, then
from selenium.webdriver.common.by import By

@given("the TaskFlow application is open")
def step_open_application(context):
    assert "TaskFlow" in context.driver.title

@when("the user enters valid login credentials")
def step_enter_credentials(context):
    context.driver.find_element(
        By.ID, "username"
    ).send_keys("admin")

    context.driver.find_element(
        By.ID, "password"
    ).send_keys("admin123")

@when("the user clicks the login button")
def step_click_login(context):
    context.driver.find_element(
        By.ID, "login-btn"
    ).click()

@then("the task dashboard should be displayed")
def step_verify_dashboard(context):
    dashboard = context.driver.find_element(
        By.ID, "task-section"
    )

    assert dashboard.is_displayed()
