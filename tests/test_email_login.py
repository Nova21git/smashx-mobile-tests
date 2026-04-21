from data.test_users import TEST_EMAIL_EXISTING, TEST_PASSWORD
from pages.start_page import StartPage
from pages.login_page import LoginPage
from pages.password_login_page import PasswordLoginPage
from pages.profile_page import ProfilePage


def test_login_valid_email(driver):
    start = StartPage(driver)
    start.click_login()  # если на стартовом экране есть кнопка "Войти"

    login = LoginPage(driver)
    login.switch_to_email()
    login.go_to_password_login()

    pwd = PasswordLoginPage(driver)
    pwd.enter_email(TEST_EMAIL_EXISTING)
    pwd.enter_password(TEST_PASSWORD)
    pwd.click_login()

    profile = ProfilePage(driver)
    assert profile.is_opened()
