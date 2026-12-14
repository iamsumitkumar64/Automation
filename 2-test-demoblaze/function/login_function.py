from selenium.webdriver.support import expected_conditions as EC
from config.web_driver_wait_config import WebDriverWaitConfig
from object.login_object import LoginObjects

class LoginFunction:
    def __init__(self, driver):
        self.loginObjects = LoginObjects()
        self.wait = WebDriverWaitConfig(driver)
        self.fields = {
            "username": self.loginObjects.login_username,
            "password": self.loginObjects.login_password,
        }

    def open_login_modal(self):
        self.wait.wait(EC.element_to_be_clickable, self.loginObjects.login_modal_open_button).click()

    def is_login_modal_displayed(self):
        return self.wait.wait(EC.visibility_of_element_located, self.loginObjects.login_modal_container).is_displayed()

    def insert_field(self, field_name, value):
        self.wait.wait(EC.visibility_of_element_located, self.fields[field_name]).send_keys(value)

    def click_login_button(self):
        self.wait.wait(EC.element_to_be_clickable, self.loginObjects.login_button).click()

    def click_cancel_button(self):
        self.wait.wait(EC.element_to_be_clickable, self.loginObjects.login_cancel_button).click()

    def is_login_modal_closed(self):
        return self.wait.wait(EC.invisibility_of_element_located, self.loginObjects.login_modal_container)
