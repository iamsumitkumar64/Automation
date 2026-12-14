from selenium.webdriver.common.by import By

class LoginObjects:
    login_modal= (By.XPATH,"//a[@id='login2']")
    login_username = (By.XPATH, "//input[@id='loginusername']")
    login_password = (By.XPATH, "//input[@id='loginpassword']")
    login_button = (By.XPATH, "//button[normalize-space()='Log in']")