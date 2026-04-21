from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class StartPage(BasePage):

    REGISTER = (AppiumBy.XPATH, "//*[@text='Зарегистрироваться']")

    def click_register(self):
        self.tap(self.REGISTER)