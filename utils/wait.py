from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def wait_for(driver, locator, timeout=5):
    return WebDriverWait(driver, timeout).until(
        EC.presence_of_element_located(locator)
    )
