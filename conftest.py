import pytest
import allure
from appium import webdriver
from appium.options.android import UiAutomator2Options


@pytest.fixture
def driver(request):
    caps = {
        "platformName": "Android",
        "appium:automationName": "UiAutomator2",
        "appium:deviceName": "Android Emulator",
        "appium:appPackage": "com.smashx.smashxmobile",
        "appium:appActivity": "com.smashx.smashxmobile.MainActivity",
        "appium:noReset": True
    }

    options = UiAutomator2Options().load_capabilities(caps)

    driver = webdriver.Remote(
        command_executor="http://127.0.0.1:4723",
        options=options
    )

    yield driver

    if request.node.rep_call.failed:
        allure.attach(
            driver.get_screenshot_as_png(),
            name="screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
