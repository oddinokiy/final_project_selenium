from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .base_page import BasePage
from .locators import ProductPageLocators


class ProductPage(BasePage):
    def add_to_basket(self):
        WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable(ProductPageLocators.BASKET_BUTTON)
        ).click()

    def should_be_product_name_correct(self):
        product_name = self.browser.find_element(
            *ProductPageLocators.PRODUCT_NAME
        ).text
        message_name = self.browser.find_element(
            *ProductPageLocators.SUCCESS_MESSAGE_PRODUCT_NAME
        ).text
        assert product_name == message_name, "Product name in the message is incorrect"

    def should_be_price_correct(self):
        product_price = self.browser.find_element(
            *ProductPageLocators.PRODUCT_PRICE
        ).text
        WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(
                ProductPageLocators.SUCCESS_MESSAGE_PRICE
            )
        )
        message_price = self.browser.find_element(
            *ProductPageLocators.SUCCESS_MESSAGE_PRICE
        ).text
        assert product_price == message_price, "Price in the message is incorrect"

    def should_not_see_success_message(self):
        assert self.is_not_element_present(
            *ProductPageLocators.SUCCESS_MESSAGE
        ), "Success message is visible but should be absent"

    def should_success_message_disappear(self):
        assert self.is_disappeared(
            *ProductPageLocators.SUCCESS_MESSAGE
        ), "Success message did not disappear"
