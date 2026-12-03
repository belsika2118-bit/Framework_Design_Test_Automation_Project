
Feature: TaskFlow Login

  Scenario: Successful login
    Given the TaskFlow application is open
    When the user enters valid login credentials
    And the user clicks the login button
    Then the task dashboard should be displayed
