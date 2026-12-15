import time
from config.driver_config import DriverConfig
from config.env_config import EnvConfig
from process.cart_function import CartProcess
from process.product_process import ProductProcess
from process.signup_process import SignupProcess
from process.logout_process import LogoutProcess
from process.login_process import LoginProcess
from process.contact_process import ContactProcess

class TestDemoblaze:
    def __init__(self):
        self.driver = DriverConfig.get_driver()
        self.driver.get(EnvConfig.get_WEB_PAGE_URL() or '')

    def test_demoblaze(self):
        username = f"testuser_{int(time.time())}"
        password = "testpassword"

        signupProcess = SignupProcess(self.driver)
        signupProcess.process(username, password)

        loginProcess = LoginProcess(self.driver)
        loginProcess.process(username, password)

        contactProcess = ContactProcess(self.driver)
        contactProcess.process("testuser", "testpassword", "testpassword")

        productProcess = ProductProcess(self.driver)
        productProcess.process()

        cartProcess = CartProcess(self.driver)
        cartProcess.click_place_order_button()

        logoutProcess = LogoutProcess(self.driver)
        logoutProcess.process()

if __name__ == "__main__":
    test = TestDemoblaze()
    try:
        test.test_demoblaze()
    finally:
        DriverConfig.quit_driver()