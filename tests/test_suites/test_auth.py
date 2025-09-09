import pytest
from selenium import webdriver
from tests.pages.login_page import LoginPage
from tests.pages.register_page import RegisterPage

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://conduit-realworld-example-app.fly.dev/")
    yield driver
    driver.quit()

def test_register_and_login(driver):
    driver.find_element("link text", "Sign up").click()
    register = RegisterPage(driver)
    register.register("testuser123", "testuser123@example.com", "Password123")
    assert "Your Feed" in driver.page_source

    driver.find_element("link text", "Settings").click()
    driver.find_element("link text", "Logout").click()

    driver.find_element("link text", "Sign in").click()
    login = LoginPage(driver)
    login.login("testuser123@example.com", "Password123")
    assert "Your Feed" in driver.page_source

def test_invalid_login(driver):
    driver.find_element("link text", "Sign in").click()
    login = LoginPage(driver)
    login.login("wrong@example.com", "wrongpass")
    assert "email or password is invalid" in driver.page_source
