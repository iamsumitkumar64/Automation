import os
from config.driver_config import DriverConfig
from config.env_config import EnvConfig
from data.contact_data import ContactData
from data.purchase_data import PurchaseData
from data.authenticate_data import AuthenticateData
from process.cart_process import CartProcess
from process.product_process import ProductProcess
from process.signup_process import SignupProcess
from process.logout_process import LogoutProcess
from process.login_process import LoginProcess
from process.contact_process import ContactProcess

class TestDemoblaze:
    def __init__(self):
        self.driver = DriverConfig.get_driver()
        self.driver.get(EnvConfig.get_web_page_url() or '')

    def test_demoblaze(self):
        os.makedirs("screenshots", exist_ok=True)
        authenticate_data = AuthenticateData().get_data()
        contact_data = ContactData().get_data()
        purchase_data = PurchaseData().get_data()

        signupProcess = SignupProcess(self.driver)
        signupProcess.process(authenticate_data.username, authenticate_data.password)
        self.driver.save_screenshot("screenshots/01_signup.png")

        loginProcess = LoginProcess(self.driver)
        loginProcess.process(authenticate_data.username, authenticate_data.password)
        self.driver.save_screenshot("screenshots/02_login.png")

        contactProcess = ContactProcess(self.driver)
        contactProcess.process(contact_data.email, contact_data.name, contact_data.message)
        self.driver.save_screenshot("screenshots/03_contact.png")

        productProcess = ProductProcess(self.driver)
        productProcess.process()
        self.driver.save_screenshot("screenshots/04_product.png")

        cartProcess = CartProcess(self.driver)
        cartProcess.process(
            purchase_data.name,
            purchase_data.country,
            purchase_data.city,
            purchase_data.credit_card,
            purchase_data.month,
            purchase_data.year,
        )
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