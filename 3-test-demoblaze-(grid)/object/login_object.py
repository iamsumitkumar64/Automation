from selenium.webdriver.common.by import By

class LoginObjects:
    login_modal_open_button= (By.XPATH,"//a[@id='login2']")
    login_modal_container = (By.XPATH, "//div[@id='logInModal']")
    login_username = (By.XPATH, "//input[@id='loginusername']")
    login_password = (By.XPATH, "//input[@id='loginpassword']")
    login_button = (By.XPATH, "//button[normalize-space()='Log in']")
    login_cancel_button = (By.XPATH, "//div[@id='logInModal']//button[normalize-space()='Close']")