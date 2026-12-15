from config.web_driver_wait_config import WebDriverWaitConfig
from object.cart_object import CartObject
from selenium.webdriver.support import expected_conditions as EC

class CartFunction:
    def __init__(self, driver):
        self.cartObject = CartObject()
        self.wait = WebDriverWaitConfig(driver)

    def open_cart(self):
        self.wait.wait(EC.element_to_be_clickable, self.cartObject.cart_button).click()

    def click_place_order_button(self):
        self.wait.wait(EC.element_to_be_clickable, self.cartObject.place_order_button).click()

    def is_order_modal_displayed(self):
        return self.wait.wait(EC.visibility_of_element_located, self.cartObject.order_modal_container).is_displayed()
    
    def is_order_modal_closed(self):
        return self.wait.wait(EC.element_to_be_clickable, self.cartObject.close_order_modal_button).click()