from selenium import webdriver
from selenium.webdriver.chrome.service import Service


class DriverFactory:
    @staticmethod
    def get_driver():
        service = Service('../driver/chromedriver.exe')
        driver = webdriver.Chrome(service=service)
        driver.maximize_window()
        return driver