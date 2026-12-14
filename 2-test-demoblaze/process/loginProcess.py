from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from config.webDriverWaitConfig import WebDriverWaitConfig
from object.loginObject import LoginObjects


class LoginProcess:
    def __init__(self, driver):
        self.driver = driver
        self.loginObjects = LoginObjects()
        self.wait = WebDriverWaitConfig(driver)

    def login(self, username, password):
        self.wait.wait(EC.element_to_be_clickable, self.loginObjects.login_modal).click()

        self.wait.wait(EC.visibility_of_element_located, self.loginObjects.login_username).send_keys(username)
        self.wait.wait(EC.visibility_of_element_located, self.loginObjects.login_password).send_keys(password)
        self.wait.wait(EC.element_to_be_clickable, self.loginObjects.login_button).click()
        self.wait.wait(EC.invisibility_of_element_located, (By.ID, "logInModal"))
