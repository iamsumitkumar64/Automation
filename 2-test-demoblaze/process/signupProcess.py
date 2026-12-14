from object.signupObject import SignupObjects

class SignupProcess:
    def __init__(self,driver):
        self.driver=driver
        self.signupObjects=SignupObjects()

    def signup(self,username,password):
        self.driver.find_element(*self.signupObjects.signup_modal).click()
        self.driver.implicitly_wait(10)

        self.driver.find_element(*self.signupObjects.signup_username).send_keys(username)
        self.driver.find_element(*self.signupObjects.signup_password).send_keys(password)
        self.driver.find_element(*self.signupObjects.signup_button).click()
        self.driver.implicitly_wait(10)