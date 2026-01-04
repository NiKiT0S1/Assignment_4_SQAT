from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SearchResultPage:
    def __init__(self, driver):
        self.driver = driver
        self.first_ticket_button_css = "button[data-test-id='direct-schedule-group-0']"
        self.buy_button_css = "button[data-test-id='proposal-2-button']"

    def switch_to_results_tab(self):
        if len(self.driver.window_handles) > 1:
            self.driver.switch_to.window(self.driver.window_handles[-1])
            print("✅ Переключились на вкладку с результатами")

    def select_first_ticket(self):
        # === Шаг 8: Ждём кнопку первого билета ===
        first_ticket_button = WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, self.first_ticket_button_css)
            )
        )

        # === Шаг 9: Кликаем по первому билету ===
        first_ticket_button.click()
        print("✅ Первый билет выбран (direct-schedule-group-0)")

    # def click_buy_button(self):
    #     # === Шаг 10: Кнопка "Купить" ===
    #     buy_button = WebDriverWait(self.driver, 30).until(
    #         EC.element_to_be_clickable(
    #             (By.CSS_SELECTOR, self.buy_button_css)
    #         )
    #     )
    #     buy_button.click()
    #     print("✅ Нажата кнопка 'Купить'")
    def click_buy_button(self):
        # === Шаг 10: Кликаем "Ещё ... предложений" ===
        import time
        more_offers_button = WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "div[data-test-id='drawer-show-more-button']")
            )
        )
        more_offers_button.click()
        print("✅ Нажата кнопка 'Ещё предложений'")
        time.sleep(2)

        # === Шаг 10.1: Ищем Wingie и кликаем "Купить" ===
        wingie_buy_button = WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "button[data-test-id='blet-proposal-modal-proposal-9-button']")
            )
        )
        wingie_buy_button.click()
        print("✅ Нажата кнопка 'Купить' для Wingie")

    def switch_to_booking_tab(self):
        # === Шаг 11: Ждём новую вкладку ===
        WebDriverWait(self.driver, 10).until(lambda d: len(d.window_handles) > 1)

        # === Шаг 12: Переключаемся на последнюю вкладку ===
        self.driver.switch_to.window(self.driver.window_handles[-1])
        print("✅ Переключились на страницу оформления билета")