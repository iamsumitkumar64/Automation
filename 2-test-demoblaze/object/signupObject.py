from selenium.webdriver.common.by import By

class SignupObjects:
    signup_modal= (By.XPATH,"//a[@id='signin2']")
    signup_username = (By.XPATH, "//input[@id='sign-username']")
    signup_password = (By.XPATH, "//input[@id='sign-username']")
    signup_button = (By.XPATH, "//button[normalize-space()='Sign up']")