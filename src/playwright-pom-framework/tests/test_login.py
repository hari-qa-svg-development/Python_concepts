from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

def test_valid_login(page):
    login = LoginPage(page)
    dashboard = DashboardPage(page)

    login.navigate()
    login.login('user1','Password@123')

    assert dashboard.is_dashboard_visible()

    dashboard.logout()