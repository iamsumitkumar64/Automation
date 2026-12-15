from selenium.webdriver.common.by import By

class CartObject:
    cart_button = (By.XPATH, "//a[normalize-space()='Cart']")
    place_order_button = (By.XPATH, "//button[normalize-space()='Place Order']")
    order_modal_container = (By.XPATH, "//div[@id='orderModal']")
    close_order_modal_button = (By.XPATH, "//div[@id='orderModal']//button[@type='button'][normalize-space()='Close']")