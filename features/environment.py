"""Set up and close the headless browser."""
import shutil
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service


def before_scenario(context, scenario):
    """Open a fresh browser for each scenario."""
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    binary = shutil.which("chromium")
    driver = shutil.which("chromedriver")
    if binary:
        options.binary_location = binary
    if driver:
        context.driver = webdriver.Chrome(service=Service(driver), options=options)
    else:
        context.driver = webdriver.Chrome(options=options)
    context.driver.get((Path(__file__).resolve().parents[1] / "index.html").as_uri())


def after_scenario(context, scenario):
    """Close the browser even when a test fails."""
    if hasattr(context, "driver"):
        context.driver.quit()
