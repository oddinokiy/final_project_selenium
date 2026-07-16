import time

import pytest

from pages.basket_page import BasketPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.product_page import ProductPage


BASE_URL = "https://selenium1py.pythonanywhere.com/en-gb/"
PRODUCT_URL = f"{BASE_URL}catalogue/coders-at-work_207/"
DETAILS_URL = f"{BASE_URL}catalogue/the-city-and-the-stars_95/"

PROMO_URLS = [
    f"{PRODUCT_URL}?promo=offer0",
    f"{PRODUCT_URL}?promo=offer1",
    f"{PRODUCT_URL}?promo=offer2",
    f"{PRODUCT_URL}?promo=offer3",
    f"{PRODUCT_URL}?promo=offer4",
    f"{PRODUCT_URL}?promo=offer5",
    f"{PRODUCT_URL}?promo=offer6",
    pytest.param(
        f"{PRODUCT_URL}?promo=offer7",
        marks=pytest.mark.xfail(reason="Known promo calculation issue"),
    ),
    f"{PRODUCT_URL}?promo=offer8",
    f"{PRODUCT_URL}?promo=offer9",
]


def test_guest_can_add_regular_product_to_basket(browser):
    page = ProductPage(browser, PRODUCT_URL)
    page.open()
    page.add_to_basket()
    page.should_be_product_name_correct()
    page.should_be_price_correct()


def test_guest_can_add_new_year_promo_product_to_basket(browser):
    url = (
        f"{BASE_URL}catalogue/the-shellcoders-handbook_209/"
        "?promo=newYear"
    )
    page = ProductPage(browser, url)
    page.open()
    page.add_to_basket()
    page.solve_quiz_and_get_code()
    page.should_be_product_name_correct()
    page.should_be_price_correct()


@pytest.mark.need_review
@pytest.mark.parametrize("link", PROMO_URLS)
def test_guest_can_add_promo_product_to_basket(browser, link):
    page = ProductPage(browser, link)
    page.open()
    page.add_to_basket()
    page.solve_quiz_and_get_code()
    page.should_be_product_name_correct()
    page.should_be_price_correct()


@pytest.mark.xfail(reason="Known issue: success message remains visible")
def test_success_message_disappears_after_adding_product(browser):
    page = ProductPage(browser, PRODUCT_URL)
    page.open()
    page.add_to_basket()
    page.should_success_message_disappear()


def test_guest_can_see_login_link_on_product_page(browser):
    page = ProductPage(browser, DETAILS_URL)
    page.open()
    page.should_be_login_link()


@pytest.mark.need_review
def test_guest_can_open_login_page_from_product_page(browser):
    page = ProductPage(browser, DETAILS_URL)
    page.open()
    page.go_to_login_page()

    login_page = LoginPage(browser, browser.current_url)
    login_page.should_be_login_page()


@pytest.mark.need_review
def test_guest_sees_empty_basket_from_product_page(browser):
    page = MainPage(browser, BASE_URL)
    page.open()
    page.go_to_basket()

    basket = BasketPage(browser, browser.current_url)
    basket.should_be_empty_basket()
    basket.should_have_empty_basket_text()


@pytest.mark.registration
class TestRegisteredUserProductPage:
    @pytest.fixture(autouse=True)
    def register_user(self, browser):
        page = MainPage(browser, BASE_URL)
        page.open()
        page.go_to_login_page()

        login_page = LoginPage(browser, browser.current_url)
        email = f"qa_{time.time_ns()}@example.com"
        login_page.register_new_user(email, "StrongPass123!")
        login_page.should_be_authorized_user()

    def test_user_does_not_see_success_message_before_action(self, browser):
        page = ProductPage(browser, PRODUCT_URL)
        page.open()
        page.should_not_see_success_message()

    @pytest.mark.need_review
    def test_user_can_add_product_to_basket(self, browser):
        page = ProductPage(browser, PRODUCT_URL)
        page.open()
        page.add_to_basket()
        page.should_be_product_name_correct()
        page.should_be_price_correct()
