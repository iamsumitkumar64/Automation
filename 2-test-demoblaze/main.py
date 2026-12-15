import os
import time
from config.driver_config import DriverConfig
from config.env_config import EnvConfig
from process.cart_process import CartProcess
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
        os.makedirs("screenshots", exist_ok=True)
        username = f"testuser_{int(time.time())}"
        password = "testpassword"

        signupProcess = SignupProcess(self.driver)
        signupProcess.process(username, password)
        self.driver.save_screenshot("screenshots/01_signup.png")

        loginProcess = LoginProcess(self.driver)
        loginProcess.process(username, password)
        self.driver.save_screenshot("screenshots/02_login.png")

        contactProcess = ContactProcess(self.driver)
        contactProcess.process("testuser", "testpassword", "testpassword")
        self.driver.save_screenshot("screenshots/03_contact.png")

        productProcess = ProductProcess(self.driver)
        productProcess.process()
        self.driver.save_screenshot("screenshots/04_product.png")

        cartProcess = CartProcess(self.driver)
        cartProcess.process("testuser", "USA", "New York", "1234567890123456", "12", "2026")
        self.driver.save_screenshot("screenshots/05_cart.png")

        logoutProcess = LogoutProcess(self.driver)
        logoutProcess.process()
        self.driver.save_screenshot("screenshots/06_logout.png")

if __name__ == "__main__":
    test = TestDemoblaze()
    try:
        test.test_demoblaze()
    finally:
        DriverConfig.quit_driver()