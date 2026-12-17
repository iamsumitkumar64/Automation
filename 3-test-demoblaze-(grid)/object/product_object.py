from selenium.webdriver.common.by import By

class ProductObject:
    add_to_cart_button = (By.XPATH,"//a[normalize-space()='Add to cart']")

    @staticmethod
    def product_box(index):
        return (
            By.XPATH,
            f"//div[@id='tbodyid']/div[{index}]//a[@class='hrefch']"
        )
