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

authenticate_data = AuthenticateData().get_data()
contact_data = ContactData().get_data()
purchase_data = PurchaseData().get_data()

def get_driver():
    driver = DriverConfig.get_driver()
    driver.get(EnvConfig.get_WEB_PAGE_URL() or '')
    return driver

def test_signup():
    driver = get_driver()
    os.makedirs("screenshots", exist_ok=True)
    signupProcess = SignupProcess(driver)
    signupProcess.process(authenticate_data.username, authenticate_data.password)
    driver.save_screenshot("screenshots/01_signup.png")

def test_login():
    driver = get_driver()
    loginProcess = LoginProcess(driver)
    loginProcess.process(authenticate_data.username, authenticate_data.password)
    driver.save_screenshot("screenshots/02_login.png")

def test_contact():
    driver = get_driver()
    contactProcess = ContactProcess(driver)
    contactProcess.process(contact_data.email, contact_data.name, contact_data.message)
    driver.save_screenshot("screenshots/03_contact.png")

def test_product():
    driver = get_driver()
    productProcess = ProductProcess(driver)
    productProcess.process()
    driver.save_screenshot("screenshots/04_product.png")

def test_cart():
    driver = get_driver()
    cartProcess = CartProcess(driver)
    cartProcess.process(
        purchase_data.name,
        purchase_data.country,
        purchase_data.city,
        purchase_data.credit_card,
        purchase_data.month,
        purchase_data.year,
    )
    driver.save_screenshot("screenshots/05_cart.png")

def test_logout():
    driver = get_driver()
    logoutProcess = LogoutProcess(driver)
    logoutProcess.process()
    driver.save_screenshot("screenshots/06_logout.png")
    DriverConfig.quit_driver()