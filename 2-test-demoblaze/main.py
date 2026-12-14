import time
from config.driverConfig import DriverConfig
from config.envConfig import EnvConfig
from process.signupProcess import SignupProcess
from process.logoutProcess import LogoutProcess

class TestDemoblaze:
    def __init__(self):
        self.driver = DriverConfig.get_driver()
        self.driver.get(EnvConfig.get_web_url())

    def test_demoblaze(self):
        username = f"testuser_{int(time.time())}"
        password = "testpassword"

        signupProcess = SignupProcess(self.driver)
        signupProcess.signup(username, password)

        logoutProcess = LogoutProcess(self.driver)
        logoutProcess.logout()

if __name__ == "__main__":
    test = TestDemoblaze()
    test.test_demoblaze()
    DriverConfig.quit_driver()