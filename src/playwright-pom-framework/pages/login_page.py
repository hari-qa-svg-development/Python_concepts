from base_page import BasePage
from locators.login_locators import LoginLocators
from utils.config import BASE_URL
class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.locators = LoginLocators()

    def login(self, username, password):
        self.fill(self.locators.USERNAME, username)
        self.fill(self.locators.PASSWORD, password)
        self.click(self.locators.LOGIN_BTN)

    def get_error_message(self):
        return self.get_text(self.locators.ERROR_MSG)

    def is_error_message_visible(self):
        return self.is_visible(self.locators.ERROR_MSG)

    def navigate(self):
        self.page.goto(BASE_URL)