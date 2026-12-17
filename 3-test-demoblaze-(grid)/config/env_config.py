from dotenv import load_dotenv
import os

load_dotenv()

class EnvConfig:
    @staticmethod
    def get_web_page_url():
        return os.getenv("WEB_PAGE_URL")

    @staticmethod
    def get_generic_driver_wait():
        return int(os.getenv("GENERIC_DRIVER_WAIT", 10))  # Default to 10 seconds if not set

    @staticmethod
    def get_docker_environment():
        return os.getenv("DOCKER_ENVIRONMENT", "False").lower() == "true"  # Default to False if not set

    @staticmethod
    def get_headless_environment():
        return os.getenv("HEADLESS_WEBDRIVER_ENVIRONMENT", "False").lower() == "true"

    @staticmethod
    def get_selenium_grid_url():
        return os.getenv("SELENIUM_GRID_URL")