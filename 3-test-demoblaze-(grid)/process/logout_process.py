from function.logout_function import LogoutFunction

class LogoutProcess:
    def __init__(self, driver):
        self.logoutFunction = LogoutFunction(driver)

    def process(self):
        self.logoutFunction.click_logout_button()
