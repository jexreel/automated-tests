from selenium.webdriver.common.by import By

class ArticlePage:
    def __init__(self, driver):
        self.driver = driver
        self.new_article_link = (By.LINK_TEXT, "New Article")
        self.title_input = (By.CSS_SELECTOR, "input[placeholder='Article Title']")
        self.about_input = (By.CSS_SELECTOR, "input[placeholder*='this article']")
        self.body_textarea = (By.CSS_SELECTOR, "textarea[placeholder*='Write your article']")
        self.publish_button = (By.CSS_SELECTOR, "button[type='button']")

    def create_article(self, title, about, body):
        self.driver.find_element(*self.new_article_link).click()
        self.driver.find_element(*self.title_input).send_keys(title)
        self.driver.find_element(*self.about_input).send_keys(about)
        self.driver.find_element(*self.body_textarea).send_keys(body)
        self.driver.find_element(*self.publish_button).click()
