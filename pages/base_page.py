import time
from appium.webdriver.common.appiumby import AppiumBy
from utils.wait import wait_for
from utils.helpers import tap_bounds


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.handle_api_popup()

    def tap(self, locator):
        wait_for(self.driver, locator)
        self.driver.find_element(*locator).click()

    def type(self, locator, text):
        wait_for(self.driver, locator)
        self.driver.find_element(*locator).send_keys(text)

    def tap_bounds(self, bounds):
        tap_bounds(self.driver, bounds)

    def handle_api_popup(self):
        time.sleep(1)
        try:
            api = self.driver.find_elements(AppiumBy.XPATH, "//*[@text='API']")
            if api:
                api[0].click()
                time.sleep(1)
        except:
            pass
