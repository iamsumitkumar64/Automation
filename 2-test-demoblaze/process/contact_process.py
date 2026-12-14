from selenium.webdriver.support import expected_conditions as EC
from config.web_driver_wait_config import WebDriverWaitConfig
from object.contact_object import ContactObjects

class ContactProcess:
    def __init__(self, driver):
        self.driver = driver
        self.contactObjects = ContactObjects()
        self.wait = WebDriverWaitConfig(driver)

    def contact(self, username, email, message):
        self.wait.wait(EC.element_to_be_clickable, self.contactObjects.contact_modal_open_button).click()

        self.wait.wait(EC.visibility_of_element_located, self.contactObjects.contact_name).send_keys(username)
        self.wait.wait(EC.visibility_of_element_located, self.contactObjects.contact_email).send_keys(email)
        self.wait.wait(EC.visibility_of_element_located, self.contactObjects.contact_message).send_keys(message)
        self.wait.wait(EC.element_to_be_clickable, self.contactObjects.send_message_button).click()
        self.wait.wait(EC.alert_is_present).accept()
        self.wait.wait(EC.invisibility_of_element_located, self.contactObjects.contact_modal_container)