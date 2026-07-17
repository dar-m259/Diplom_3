import pytest

from url import MAIN_URL, FEED_URL, LOGIN_URL
from pages.main_page import MainPage
from locators.login_page_locators import LoginPageLocators
from data import EMAIL, PASSWORD
from selenium import webdriver

BROWSERS = ["chrome", "firefox"]

@pytest.fixture(params=BROWSERS)
def driver(request):
    browser = request.param
    
    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    
    yield driver
    
    driver.quit()

@pytest.fixture
def driver_main_page(driver):
    driver.get(MAIN_URL)

    return driver

@pytest.fixture
def driver_feed_page(driver):
    driver.get(FEED_URL)

    return driver

@pytest.fixture
def driver_authorized(driver):
    driver.get(LOGIN_URL)

    authorize_user = MainPage(driver)
    authorize_user.send_keys_to_element(LoginPageLocators.EMAIL_FIELD, EMAIL)
    authorize_user.send_keys_to_element(LoginPageLocators.PASSWORD_FIELD, PASSWORD)
    authorize_user.click_element(LoginPageLocators.LOG_BUTTON)

    return authorize_user
