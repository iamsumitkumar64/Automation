from selenium.webdriver.common.by import By

class SignupObjects:
    signup_modal_open_button= (By.XPATH,"//a[@id='signin2']")
    signup_modal_container = (By.XPATH, "//div[@id='signInModal']")
    signup_username = (By.XPATH, "//input[@id='sign-username']")
    signup_password = (By.XPATH, "//input[@id='sign-password']")
    signup_button = (By.XPATH, "//button[normalize-space()='Sign up']")
    signup_cancel_button = (By.XPATH, "//div[@id='signInModal']//button[normalize-space()='Close']")