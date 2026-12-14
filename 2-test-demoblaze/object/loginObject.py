from selenium.webdriver.common.by import By

class LoginObjects:
    login_modal= (By.XPATH,"//a[@id='signin2']")
    login_username = (By.XPATH, "//input[@id='sign-username']")
    login_password = (By.XPATH, "//input[@id='sign-username']")
    login_button = (By.XPATH, "//button[normalize-space()='Sign up']")