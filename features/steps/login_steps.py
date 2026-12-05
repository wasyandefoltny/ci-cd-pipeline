"""Behave steps for login scenarios."""
from behave import when, then
from pages.login_page import LoginPage


@when('I enter username "{username}" and password "{password}"')
def enter_credentials(context, username, password):
    """Submit supplied credentials."""
    LoginPage(context.driver).login(username, password)


@when("I submit the empty login form")
def submit_empty(context):
    """Submit without credentials."""
    LoginPage(context.driver).login("", "")


@then('I should see "{expected}"')
def check_message(context, expected):
    """Check the visible message."""
    actual = LoginPage(context.driver).message()
    assert actual == expected, f"Expected {expected!r}, got {actual!r}"
