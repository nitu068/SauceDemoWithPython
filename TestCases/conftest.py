import pytest
from selenium import webdriver
@pytest.fixture()
def setup(browser):
    if browser == 'chrome':
        options = webdriver.ChromeOptions()

        # Disable Chrome password manager popup
        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False
        }
        options.add_experimental_option("prefs", prefs)
        driver = webdriver.Chrome(options=options)
        driver.maximize_window()
        print("launching chrome brwoser")
    elif browser == 'firefox':
        driver = webdriver.Firefox()
        driver.maximize_window()
        print("launching Firefox brwoser")
    else:
        driver = webdriver.Ie()
        driver.maximize_window()
    return driver
def pytest_addoption(parser):
    parser.addoption("--browser")

@pytest.fixture()
def browser(request):   ## this will return the  browser value to setup method
    return request.config.getoption("--browser")

## it is hook for adding environment info to HTML Report
def pytest_configure(config):
     config._metadata = {
         "Tester": "Nitu",
         "Project Name": "SauceDemo",
         "Module Name": "customers"
     }
@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata):
    metadata.pop('JAVA_HOME', None)
    metadata.pop('Plugins', None)