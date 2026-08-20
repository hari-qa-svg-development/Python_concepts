from pages.base_page import BasePage

class DashboardPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.dashboard_title = "Dashboard"
        self.logout_btn = '#logout-button'


    def is_dashboard_visible(self):
        return self.is_visible(self.dashboard_title)


    def logout(self):
        self.click(self.logout_btn)
