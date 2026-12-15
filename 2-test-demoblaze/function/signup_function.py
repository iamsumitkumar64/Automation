from selenium.webdriver.support import expected_conditions as EC
from config.web_driver_wait_config import WebDriverWaitConfig
from object.signup_object import SignupObjects

class SignupFunction:
    def __init__(self, driver):
        self.signupObjects = SignupObjects()
        self.wait = WebDriverWaitConfig(driver)
        self.fields = {
            "username": self.signupObjects.signup_username,
            "password": self.signupObjects.signup_password,
        }

    def open_signup_modal(self):
        self.wait.wait(EC.element_to_be_clickable, self.signupObjects.signup_modal_open_button).click()

    def is_signup_modal_displayed(self):
        return self.wait.wait(EC.visibility_of_element_located, self.signupObjects.signup_modal_container).is_displayed()

    def insert_field(self, field_name, value):
        self.wait.wait(EC.visibility_of_element_located, self.fields[field_name]).send_keys(value)

    def click_signup_button(self):
        self.wait.wait(EC.element_to_be_clickable, self.signupObjects.signup_button).click()

    def click_cancel_button(self):
        self.wait.wait(EC.element_to_be_clickable, self.signupObjects.signup_cancel_button).click()

    def accept_alert(self):
        self.wait.wait(EC.alert_is_present()).accept()

    def is_signup_modal_closed(self):
        return self.wait.wait(EC.invisibility_of_element_located, self.signupObjects.signup_modal_container)
