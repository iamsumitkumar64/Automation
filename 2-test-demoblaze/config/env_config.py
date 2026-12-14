from dotenv import load_dotenv
import os

load_dotenv()

class EnvConfig:
    @staticmethod
    def get_web_url():
        return os.getenv("WEB_URL")

    @staticmethod
    def get_generic_driver_wait():
        return int(os.getenv("GENERIC_DRIVER_WAIT", 10))  # Default to 10 seconds if not set