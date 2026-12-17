from function.login_function import LoginFunction

class LoginProcess:
    def __init__(self, driver):
        self.loginFunction = LoginFunction(driver)

    def process(self, username, password):
        self.loginFunction.open_login_modal()
        self.loginFunction.is_login_modal_displayed()
        self.loginFunction.insert_field("username", username)
        self.loginFunction.insert_field("password", password)
        self.loginFunction.click_login_button()
        self.loginFunction.is_login_modal_closed()
