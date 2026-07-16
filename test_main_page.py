import pytest

from pages.basket_page import BasketPage
from pages.login_page import LoginPage
from pages.main_page import MainPage


MAIN_URL = "https://selenium1py.pythonanywhere.com/en-gb/"


def test_guest_sees_empty_basket_from_main_page(browser):
    page = MainPage(browser, MAIN_URL)
    page.open()
    page.go_to_basket()

    basket = BasketPage(browser, browser.current_url)
    basket.should_be_empty_basket()
    basket.should_have_empty_basket_text()


@pytest.mark.login_guest
class TestLoginFromMainPage:
    def test_guest_can_open_login_page(self, browser):
        page = MainPage(browser, MAIN_URL)
        page.open()
        page.go_to_login_page()

        login_page = LoginPage(browser, browser.current_url)
        login_page.should_be_login_page()

    def test_guest_can_see_login_link(self, browser):
        page = MainPage(browser, MAIN_URL)
        page.open()
        page.should_be_login_link()
