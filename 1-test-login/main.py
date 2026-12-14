from selenium import webdriver
from objects.loginObjects import LoginObjects
from config.envConfig import EnvConfig

class TestLogin:
    def get_driver(self):
        return webdriver.Chrome()

    def get_url(self, driver):
        driver.get(EnvConfig.get_web_url())

    def test_login(self):
        driver = self.get_driver()
        self.get_url(driver)
        locators = LoginObjects()

        driver.find_element(*locators.username).send_keys("student")
        driver.find_element(*locators.password).send_keys("Password123")
        driver.find_element(*locators.submit_button).click()

        driver.implicitly_wait(EnvConfig.get_generic_wait())

        driver.find_element(*locators.log_out_button).click()

        driver.implicitly_wait(EnvConfig.get_generic_wait())

        driver.quit()

if __name__ == "__main__":
    test = TestLogin()
    test.test_login()