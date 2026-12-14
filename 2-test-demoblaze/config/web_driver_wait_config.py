from selenium.webdriver.support.ui import WebDriverWait
from config.env_config import EnvConfig

class WebDriverWaitConfig:
    def __init__(self, driver):
        self.driver = driver
        self._wait = WebDriverWait(self.driver, EnvConfig.get_generic_driver_wait() or 10)

    def wait(self, condition, locator=None):
        return self._wait.until(condition(locator) if locator is not None else condition())
