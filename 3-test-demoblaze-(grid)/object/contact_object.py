from selenium.webdriver.common.by import By

class ContactObjects:
    contact_modal_open_button= (By.XPATH,"//a[normalize-space()='Contact']")
    contact_modal_container = (By.XPATH, "//div[@id='exampleModal']")
    contact_name = (By.XPATH, "//input[@id='recipient-name']")
    contact_email = (By.XPATH, "//input[@id='recipient-email']")
    contact_message = (By.XPATH, "//textarea[@id='message-text']")
    send_message_button = (By.XPATH, "//button[normalize-space()='Send message']")
    contact_cancel_button = (By.XPATH, "//div[@id='exampleModal']//button[normalize-space()='Close']")