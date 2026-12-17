from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from helper.enum.browser_enum import BrowserEnum

_CHROMIUM_DOCKER_ARGS = [
    "--headless=new",
    "--no-sandbox",
    "--disable-dev-shm-usage",
    "--disable-gpu",
    "--window-size=1920,1080",
]

BROWSER_CONFIG_MAP = {
    BrowserEnum.CHROME: {
        "options_class": ChromeOptions,
        "docker_args": _CHROMIUM_DOCKER_ARGS,
    },
    BrowserEnum.EDGE: {
        "options_class": EdgeOptions,
        "docker_args": _CHROMIUM_DOCKER_ARGS,
    },
    BrowserEnum.FIREFOX: {
        "options_class": FirefoxOptions,
        "docker_args": ["--headless"],
    },
}