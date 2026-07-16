import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def pytest_addoption(parser):
    parser.addoption(
        "--language",
        action="store",
        default="en",
        help="Browser language, for example: en, ru, fr",
    )
    parser.addoption(
        "--headless",
        action="store_true",
        help="Run Chrome without opening a browser window",
    )


@pytest.fixture
def browser(request):
    options = Options()
    language = request.config.getoption("language")
    options.add_experimental_option("prefs", {"intl.accept_languages": language})

    if request.config.getoption("headless"):
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)
    driver.set_window_size(1440, 1000)
    yield driver
    driver.quit()
