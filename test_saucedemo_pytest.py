import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


BASE_URL = "https://www.saucedemo.com/"
EXPECTED_TITLE = "Swag Labs"
EXPECTED_DASHBOARD_URL = "https://www.saucedemo.com/inventory.html"


@pytest.fixture
def driver():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()


# -------------------------
# Positive Test Cases
# -------------------------

def test_login_page_title_positive(driver):
    driver.get(BASE_URL)
    assert driver.title == EXPECTED_TITLE


def test_homepage_url_positive(driver):
    driver.get(BASE_URL)
    assert driver.current_url == BASE_URL


def test_dashboard_url_after_valid_login_positive(driver):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    assert driver.current_url == EXPECTED_DASHBOARD_URL


# -------------------------
# Negative Test Cases
# -------------------------

def test_login_page_title_negative(driver):
    driver.get(BASE_URL)
    assert driver.title != "Sauce Demo"


def test_homepage_url_negative(driver):
    driver.get(BASE_URL)
    assert driver.current_url != "https://www.saucedemo.com/login"


def test_dashboard_url_after_invalid_login_negative(driver):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("wrong_password")
    driver.find_element(By.ID, "login-button").click()

    assert driver.current_url != EXPECTED_DASHBOARD_URL

    error_msg = driver.find_element(By.CSS_SELECTOR, '[data-test="error"]').text
    assert error_msg != ""