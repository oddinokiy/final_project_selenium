# Selenium UI Automation Framework

[![Selenium checks](https://github.com/oddinokiy/final_project_selenium/actions/workflows/checks.yml/badge.svg)](https://github.com/oddinokiy/final_project_selenium/actions/workflows/checks.yml)

UI test automation project with **22 collected test cases** for the [Oscar Sandbox](https://selenium1py.pythonanywhere.com/en-gb/) e-commerce application. The suite uses Python, Selenium, Pytest, and the Page Object Model to validate login, registration, catalogue, basket, and product flows.

## Test coverage

- Login and registration page validation
- Navigation from catalogue and product pages
- Product name and price checks after adding an item to the basket
- Empty-basket validation for guest users
- Parametrized promotional scenarios, including a documented expected failure
- Registered-user and guest-user product flows
- Multilingual browser configuration through `--language`

## Tech stack

- Python 3.10+
- Selenium WebDriver and Selenium Manager
- Pytest fixtures, markers, and parametrization
- Page Object Model

## Project structure

```text
.
├── pages/                # Page objects and locators
├── conftest.py           # Browser fixture and CLI options
├── pytest.ini            # Pytest settings and markers
├── test_login_page.py
├── test_main_page.py
└── test_product_page.py
```

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
pytest --language=en
```

Run Chrome in headless mode:

```bash
pytest --headless --language=en
```

Collect all cases without starting Chrome or accessing the sandbox:

```bash
pytest --collect-only -q
```

The `registration` marker identifies scenarios that create a disposable sandbox account. To run the guest scenarios in the external Oscar sandbox:

```bash
pytest --headless --language=en -m "not registration"
```

GitHub Actions collects the suite on pushes to main and on pull requests. A manual workflow run also opens Oscar in headless Chrome and checks the login link, login navigation, and the login and registration forms.

Two cases are marked as expected failures. A browser run requires Chrome and access to the Oscar sandbox.

## Author

[Nikita Sharoiko-Shakhrai](https://www.linkedin.com/in/nikita-sharoiko-shakhrai-543aba267/) — QA Engineer focused on Python test automation.
