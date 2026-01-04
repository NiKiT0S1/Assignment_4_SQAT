from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://www.aviasales.kz/"
        self.to_input_id = "avia_form_destination-input"
        self.when_button_xpath = "//button[contains(@placeholder, 'Когда') or contains(., 'Когда')]"
        self.return_button_xpath = "//button[contains(@placeholder, 'Обратно') or contains(., 'Обратно')]"
        self.search_button_xpath = "//button[contains(., 'Найти билеты')]"

    def open(self):
        self.driver.get(self.url)
        print("✅ Страница загружена")
        time.sleep(2)

    def enter_destination(self, city):
        to_input = WebDriverWait(self.driver, 5).until(
            EC.visibility_of_element_located((By.ID, self.to_input_id))
        )
        to_input.clear()
        to_input.send_keys(city)
        time.sleep(1)
        to_input.send_keys(Keys.ENTER)
        print(f"✅ Город назначения введен: {city}")
        time.sleep(2)

    def select_dates(self, departure_day, departure_month, return_day, return_month):
        # === Шаг 4: Клик по полю "Когда" ===
        when_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.when_button_xpath))
        )
        when_button.click()
        time.sleep(1)

        # === Шаг 4.1: Выбор даты вылета ===
        departure_date_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, f"//table//button[not(@disabled) and contains(@aria-label, '{departure_day} {departure_month}')]")
            )
        )
        departure_date_btn.click()
        print(f"✅ Дата вылета выбрана: {departure_day} {departure_month}")
        time.sleep(1)

        # === Шаг 5: Клик по полю "Обратно" ===
        return_button = WebDriverWait(self.driver, 5).until(
            EC.element_to_be_clickable((By.XPATH, self.return_button_xpath))
        )
        return_button.click()
        time.sleep(1)

        # === Шаг 5.1: Выбор даты возврата ===
        return_date_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, f"//table//button[not(@disabled) and contains(@aria-label, '{return_day} {return_month}')]")
            )
        )
        return_date_btn.click()
        print(f"✅ Дата возврата выбрана: {return_day} {return_month}")
        time.sleep(1)

    def click_search(self):
        search_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.search_button_xpath))
        )
        search_button.click()
        print("✅ Кнопка 'Найти билеты' нажата")
        time.sleep(3)