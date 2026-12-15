from function.cart_function import CartFunction

class CartProcess:
    def __init__(self, driver):
        self.CartFunction = CartFunction(driver)

    def click_place_order_button(self):
        self.CartFunction.open_cart()
        self.CartFunction.click_place_order_button()
        self.CartFunction.is_order_modal_displayed()
        self.CartFunction.is_order_modal_closed()