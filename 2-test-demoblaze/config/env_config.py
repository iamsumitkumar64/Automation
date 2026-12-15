from dotenv import load_dotenv
import os

load_dotenv()

class EnvConfig:
    @staticmethod
    def get_WEB_PAGE_URL():
        return os.getenv("WEB_PAGE_URL")

    @staticmethod
    def get_generic_driver_wait():
        return int(os.getenv("GENERIC_DRIVER_WAIT", 10))  # Default to 10 seconds if not set