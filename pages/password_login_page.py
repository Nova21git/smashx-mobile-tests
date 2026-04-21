from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class PasswordLoginPage(BasePage):

    EMAIL_INPUT = (AppiumBy.XPATH, "//android.widget.EditText[1]")
    PASSWORD_INPUT = (AppiumBy.XPATH, "//android.widget.EditText[2]")
    LOGIN_BUTTON = (AppiumBy.XPATH, "//*[@text='Войти']")

    def enter_email(self, email):
        self.type_text(*self.EMAIL_INPUT, email)

    def enter_password(self, pwd):
        self.type_text(*self.PASSWORD_INPUT, pwd)

    def click_login(self):
        self.tap_element(*self.LOGIN_BUTTON)