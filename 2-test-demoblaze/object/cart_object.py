from selenium.webdriver.common.by import By

class CartObject:
    cart_button = (By.XPATH, "//a[normalize-space()='Cart']")
    cart_table_data = (By.TAG_NAME, "td")
    place_order_button = (By.XPATH, "//button[normalize-space()='Place Order']")
    order_modal_container = (By.XPATH, "//div[@id='orderModal']")
    close_order_modal_button = (By.XPATH, "//div[@id='orderModal']//button[@type='button'][normalize-space()='Close']")
    order_name = (By.XPATH, "//input[@id='name']")
    order_country = (By.XPATH, "//input[@id='country']")
    order_city = (By.XPATH, "//input[@id='city']")
    order_card = (By.XPATH, "//input[@id='card']")
    order_month = (By.XPATH, "//input[@id='month']")
    order_year = (By.XPATH, "//input[@id='year']")
    purchase_button = (By.XPATH, "//button[normalize-space()='Purchase']")
    purchase_modal_ok_button = (By.XPATH, "//button[normalize-space()='OK']")