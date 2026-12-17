from selenium import webdriver
from config.env_config import EnvConfig
from helper.map.browser_map import BROWSER_CONFIG_MAP
from helper.enum.browser_enum import BrowserEnum
import sys

class DriverConfig:
    driver = None

    @classmethod
    def get_driver(cls, browser: str | None = None):
        if browser is None:
            browser = sys.argv[1] if len(sys.argv) > 1 else BrowserEnum.CHROME.value

        browser_type = BrowserEnum(browser.lower())
        config = BROWSER_CONFIG_MAP[browser_type]
        options = config["options_class"]()

        if EnvConfig.get_browser_restrict_environment():
            for arg in config["docker_args"]:
                if(EnvConfig().get_headless_mode() == False):
                    continue
                options.add_argument(arg)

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