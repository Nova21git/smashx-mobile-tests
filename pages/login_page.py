from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class LoginPage(BasePage):

    EMAIL = (AppiumBy.XPATH, "//*[@text='Почта']")
    EMAIL_REGISTER = (AppiumBy.XPATH, "//*[@text='Регистрация']")

    def switch_to_email(self):
        self.tap(self.EMAIL)

    def go_to_email_registration(self):
        self.tap(self.EMAIL_REGISTER)
