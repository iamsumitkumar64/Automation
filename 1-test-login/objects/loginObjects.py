from selenium.webdriver.common.by import By

class LoginObjects:
    username = (By.ID, "username")
    password = (By.ID, "password")
    submit_button = (By.ID, "submit")
    log_out_button = (By.XPATH, "//a[normalize-space()='Log out']")