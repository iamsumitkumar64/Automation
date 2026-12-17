from function.product_function import ProductFunction

class ProductProcess:
    def __init__(self,driver) -> None:
        self.product_function=ProductFunction(driver)

    def process(self) ->None:
        self.product_function.click_product(1) #1st product
        self.product_function.add_to_cart()
        self.product_function.accept_alert()