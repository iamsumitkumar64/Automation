from function.cart_function import CartFunction

class CartProcess:
    def __init__(self, driver):
        self.CartFunction = CartFunction(driver)

    def click_place_order_button(self):
        self.CartFunction.open_cart()
        self.CartFunction.click_place_order_button()

    def process(self, name, country, city, card, month, year):
        self.CartFunction.open_cart()
        self.CartFunction.is_order_data_displayed()
        self.CartFunction.click_place_order_button()
        self.CartFunction.is_order_modal_displayed()
        self.CartFunction.insert_field("name", name)
        self.CartFunction.insert_field("country", country)
        self.CartFunction.insert_field("city", city)
        self.CartFunction.insert_field("card", card)
        self.CartFunction.insert_field("month", month)
        self.CartFunction.insert_field("year", year)
        self.CartFunction.click_purchase_button()
        self.CartFunction.is_order_modal_displayed()
        self.CartFunction.is_order_modal_closed()
        self.CartFunction.click_purchase_modal_ok_button()