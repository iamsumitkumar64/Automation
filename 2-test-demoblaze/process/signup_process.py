from selenium.common.exceptions import TimeoutException
from function.signup_function import SignupFunction

class SignupProcess:
    def __init__(self, driver):
        self.signupFunction = SignupFunction(driver)

    def process(self, username, password):
        self.signupFunction.open_signup_modal()
        self.signupFunction.is_signup_modal_displayed()
        self.signupFunction.insert_field("username", username)
        self.signupFunction.insert_field("password", password)
        self.signupFunction.click_signup_button()
        self.signupFunction.accept_alert()
        try:
            self.signupFunction.is_signup_modal_closed()
        except TimeoutException:
            self.signupFunction.click_cancel_button()
            self.signupFunction.is_signup_modal_closed()
