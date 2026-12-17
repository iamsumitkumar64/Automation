from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from config.env_config import EnvConfig
import sys

class DriverConfig:
    driver = None

    @classmethod
    def get_driver(cls, browser: str = "chrome"):
        browser = " ".join(sys.argv[1:]) # For giving cli browser choosing capability
        browser = browser.lower()

        if browser == "firefox":
            options = FirefoxOptions()
        elif browser == "edge":
            options = EdgeOptions()
        else:
            options = ChromeOptions()

        if EnvConfig.get_docker_environment() == True:
            if(EnvConfig().get_headless_environment() == True):
                options.add_argument("--headless=new" if browser != "firefox" else "--headless")

            if browser != "firefox":
                options.add_argument("--no-sandbox")
                options.add_argument("--disable-dev-shm-usage")
                options.add_argument("--disable-gpu")
                options.add_argument("--window-size=1920,1080")

        if cls.driver is None:
            grid_url = EnvConfig.get_selenium_grid_url()
            if not grid_url:
                raise ValueError("SELENIUM_GRID_URL is not set")

            cls.driver = webdriver.Remote(command_executor=grid_url, options=options)
            cls.driver.maximize_window()

        return cls.driver

    @classmethod
    def quit_driver(cls):
        if cls.driver:
            cls.driver.quit()
            cls.driver = None