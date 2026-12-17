from selenium.webdriver.support import expected_conditions as EC
from config.web_driver_wait_config import WebDriverWaitConfig
from object.logout_object import LogoutObjects

class LogoutFunction:
    def __init__(self, driver):
        self.logoutObjects = LogoutObjects()
        self.wait = WebDriverWaitConfig(driver)

    def click_logout_button(self):
        self.wait.wait(EC.element_to_be_clickable, self.logoutObjects.logout_button).click()
