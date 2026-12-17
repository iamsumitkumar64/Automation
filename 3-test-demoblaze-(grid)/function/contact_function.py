from selenium.webdriver.support import expected_conditions as EC
from config.web_driver_wait_config import WebDriverWaitConfig
from object.contact_object import ContactObjects

class ContactFunction:
    def __init__(self, driver):
        self.contactObjects = ContactObjects()
        self.wait = WebDriverWaitConfig(driver)
        self.fields = {
            "name": self.contactObjects.contact_name,
            "email": self.contactObjects.contact_email,
            "message": self.contactObjects.contact_message,
        }

    def open_contact_modal(self):
        self.wait.wait(EC.element_to_be_clickable, self.contactObjects.contact_modal_open_button).click()

    def is_contact_modal_displayed(self):
        return self.wait.wait(EC.visibility_of_element_located, self.contactObjects.contact_modal_container).is_displayed()

    def insert_field(self, field_name, value):
        self.wait.wait(EC.visibility_of_element_located, self.fields[field_name]).send_keys(value)

    def click_send_message_button(self):
        self.wait.wait(EC.element_to_be_clickable, self.contactObjects.send_message_button).click()

    def click_cancel_button(self):
        self.wait.wait(EC.element_to_be_clickable, self.contactObjects.contact_cancel_button).click()

    def accept_alert(self):
        self.wait.wait(EC.alert_is_present()).accept()

    def is_contact_modal_closed(self):
        return self.wait.wait(EC.invisibility_of_element_located, self.contactObjects.contact_modal_container)
