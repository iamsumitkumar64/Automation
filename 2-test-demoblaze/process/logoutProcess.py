from object.logoutObject import LogoutObjects

class LogoutProcess:
    def __init__(self,driver):
        self.driver=driver
        self.logoutObject=LogoutObjects()

    def logout(self):
        self.driver.find_element(*self.logoutObject.logout_button).click()
        self.driver.implicitly_wait(10)