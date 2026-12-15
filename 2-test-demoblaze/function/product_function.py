from config.env_config import EnvConfig
from config.web_driver_wait_config import WebDriverWaitConfig
from object.product_object import ProductObject
from selenium.webdriver.support import expected_conditions as EC

class ProductFunction:
    def __init__(self, driver):
        self.product_object = ProductObject()
        self.wait = WebDriverWaitConfig(driver)

    def click_product(self,index:int=1):
        self.wait.wait(EC.element_to_be_clickable,self.product_object.product_box(index)).click()

    def add_to_cart(self) -> None:
        self.wait.wait(EC.url_changes(EnvConfig().get_WEB_PAGE_URL() or ''))
        self.wait.wait(EC.element_to_be_clickable,self.product_object.add_to_cart_button).click()

    def accept_alert(self):
        self.wait.wait(EC.alert_is_present()).accept()