"""Page object for the demo login form."""
from selenium.webdriver.common.by import By


class LoginPage:
    """Interactions with the login form."""

    def __init__(self, driver):
        self.driver = driver

    def login(self, username, password):
        """Enter credentials and submit the form."""
        self.driver.find_element(By.ID, "username").send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login").click()

    def message(self):
        """Return the visible status message."""
        return self.driver.find_element(By.ID, "message").text
