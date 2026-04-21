from appium.webdriver.common.appiumby import AppiumBy
from utils.wait import wait_for
from pages.base_page import BasePage


class ProfilePage(BasePage):

    TITLE = (AppiumBy.XPATH, "//*[@text='Профиль']")

    def is_opened(self):
        try:
            wait_for(self.driver, self.TITLE, timeout=5)
            return True
        except:
            return False
