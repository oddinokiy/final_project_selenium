from pages.login_page import LoginPage


LOGIN_URL = "https://selenium1py.pythonanywhere.com/en-gb/accounts/login/"


def test_guest_can_see_login_and_registration_forms(browser):
    page = LoginPage(browser, LOGIN_URL)
    page.open()
    page.should_be_login_page()
