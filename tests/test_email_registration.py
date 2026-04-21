from data.test_users import TEST_EMAIL_NEW, MAIL_PASSWORD, TEST_PASSWORD
from pages.start_page import StartPage
from pages.login_page import LoginPage
from pages.email_register_page import EmailRegisterPage
from pages.email_confirm_page import EmailConfirmPage
from pages.profile_page import ProfilePage


def test_register_valid_email(driver):
    start = StartPage(driver)
    start.click_register()

    login = LoginPage(driver)
    login.switch_to_email()
    login.go_to_email_registration()

    reg = EmailRegisterPage(driver)
    reg.enter_email(TEST_EMAIL_NEW)
    reg.click_checkbox()
    reg.click_get_code()

    confirm = EmailConfirmPage(driver)
    confirm.fetch_and_enter_code(TEST_EMAIL_NEW)
    confirm.click_confirm()

    reg.enter_password(TEST_PASSWORD)
    reg.enter_password_confirm(TEST_PASSWORD)
    reg.click_finish()

    profile = ProfilePage(driver)
    assert profile.is_opened()
