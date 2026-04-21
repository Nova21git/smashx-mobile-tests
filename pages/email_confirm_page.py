from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from utils.temp_mail import get_email_code



class EmailConfirmPage(BasePage):

    CODE_INPUT = (AppiumBy.XPATH, "//android.widget.EditText")
    CONFIRM = (AppiumBy.XPATH, "//*[@text='Подтвердить']")

    def fetch_and_enter_code(self, email):
        code = get_email_code(email)
        self.type(self.CODE_INPUT, code)
        return code

    def click_confirm(self):
        self.tap(self.CONFIRM)
