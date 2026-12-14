from selenium.webdriver.support import expected_conditions as EC
from config.webDriverWaitConfig import WebDriverWaitConfig
from object.logoutObject import LogoutObjects

class LogoutProcess:
    def __init__(self, driver):
        self.driver = driver
        self.logoutObject = LogoutObjects()
        self.wait = WebDriverWaitConfig(driver)

    def logout(self):
        self.wait.wait(EC.element_to_be_clickable, self.logoutObject.logout_button).click()
