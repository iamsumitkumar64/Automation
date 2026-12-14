from selenium.webdriver.support import expected_conditions as EC
from config.web_driver_wait_config import WebDriverWaitConfig
from object.signup_object import SignupObjects


class SignupProcess:
    def __init__(self, driver):
        self.driver = driver
        self.signupObjects = SignupObjects()
        self.wait = WebDriverWaitConfig(driver)

    def signup(self, username, password):
        self.wait.wait(EC.element_to_be_clickable, self.signupObjects.signup_modal_open_button).click()

        self.wait.wait(EC.visibility_of_element_located, self.signupObjects.signup_username).send_keys(username)
        self.wait.wait(EC.visibility_of_element_located, self.signupObjects.signup_password).send_keys(password)
        self.wait.wait(EC.element_to_be_clickable, self.signupObjects.signup_button).click()
        self.wait.wait(EC.alert_is_present).accept()
        self.wait.wait(EC.invisibility_of_element_located, self.signupObjects.signup_modal_container)
