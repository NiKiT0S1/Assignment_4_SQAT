from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select


class BookingPage:
    def __init__(self, driver):
        self.driver = driver
        self.email_input_id = "contact_email"
        self.phone_input_id = "contact_cellphone"
        self.first_name_id = "firstName_0"
        self.last_name_id = "lastName_0"
        self.gender_male_id = "gender_M_0"
        self.birth_day_id = "birthDateDay_0"
        self.birth_month_id = "birthDateMonth_0"
        self.birth_year_id = "birthDateYear_0"
        self.passport_id = "passportNoAll_0"
        self.passport_day_id = "passportDay_0"
        self.passport_month_id = "passportMonth_0"
        self.passport_year_id = "passportYear_0"

    def fill_contact_info(self, email, phone):
        # === Шаг 13: Ввод данных пользователя ===
        # === Email и телефон ===
        email_input = WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located((By.ID, self.email_input_id))
        )
        email_input.send_keys(email)

        phone_input = self.driver.find_element(By.ID, self.phone_input_id)
        phone_input.send_keys(phone)

    def fill_passenger_info(self, first_name, last_name):
        # === Имя и фамилия ===
        first_name_input = self.driver.find_element(By.ID, self.first_name_id)
        first_name_input.send_keys(first_name)

        last_name_input = self.driver.find_element(By.ID, self.last_name_id)
        last_name_input.send_keys(last_name)

    def select_gender_male(self):
        # === Пол ===
        gender_male = self.driver.find_element(By.ID, self.gender_male_id)
        self.driver.execute_script("arguments[0].click();", gender_male)

    def fill_birth_date(self, day, month, year):
        # === Дата рождения ===
        Select(self.driver.find_element(By.ID, self.birth_day_id)).select_by_value(day)
        Select(self.driver.find_element(By.ID, self.birth_month_id)).select_by_value(month)
        Select(self.driver.find_element(By.ID, self.birth_year_id)).select_by_value(year)

    def fill_passport_info(self, passport_no, exp_day, exp_month, exp_year):
        # === Паспорт ===
        passport_no_input = self.driver.find_element(By.ID, self.passport_id)
        passport_no_input.send_keys(passport_no)

        # === Срок действия паспорта ===
        Select(self.driver.find_element(By.ID, self.passport_day_id)).select_by_value(exp_day)
        Select(self.driver.find_element(By.ID, self.passport_month_id)).select_by_value(exp_month)
        Select(self.driver.find_element(By.ID, self.passport_year_id)).select_by_value(exp_year)