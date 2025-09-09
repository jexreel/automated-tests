import pytest
from selenium import webdriver
from tests.pages.login_page import LoginPage
from tests.pages.article_page import ArticlePage

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://conduit-realworld-example-app.fly.dev/")
    yield driver
    driver.quit()

def test_create_article(driver):
    driver.find_element("link text", "Sign in").click()
    login = LoginPage(driver)
    login.login("testuser123@example.com", "Password123")

    article = ArticlePage(driver)
    article.create_article("My First Test Article", "About testing", "This is the body of the test article.")
    assert "My First Test Article" in driver.page_source
