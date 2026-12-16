from function.contact_function import ContactFunction

class ContactProcess:
    def __init__(self, driver):
        self.contactFunction = ContactFunction(driver)

    def process(self, username, email, message):
        self.contactFunction.open_contact_modal()
        self.contactFunction.is_contact_modal_displayed()
        self.contactFunction.insert_field("email", email)
        self.contactFunction.insert_field("name", username)
        self.contactFunction.insert_field("message", message)
        self.contactFunction.click_send_message_button()
        self.contactFunction.accept_alert()
        self.contactFunction.is_contact_modal_closed()
