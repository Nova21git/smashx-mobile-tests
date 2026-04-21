from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class EmailRegisterPage(BasePage):

    EMAIL_INPUT = (AppiumBy.XPATH, "//android.widget.EditText[1]")
    CHECKBOX_BOUNDS = "[48,837][120,909]"
    GET_CODE = (AppiumBy.XPATH, "//*[@text='Получить код']")

    def enter_email(self, email):
        self.type(self.EMAIL_INPUT, email)

    def click_checkbox(self):
        self.tap_bounds(self.CHECKBOX_BOUNDS)

    def click_get_code(self):
        self.tap(self.GET_CODE)
