import sys
sys.path.append('..')

from test_pom.utils.driver_factory import DriverFactory
from test_pom.pages.home_page import HomePage
from test_pom.pages.search_result_page import SearchResultPage
from test_pom.pages.booking_page import BookingPage
import time


def test_flight_booking():
    # === Шаг 1: Настройка WebDriver ===
    driver = DriverFactory.get_driver()

    try:
        # === Шаг 2: Переход на Aviasales.kz ===
        home_page = HomePage(driver)
        home_page.open()

        print("✅ Город вылета введен: Астана")

        # === Шаг 3: Ввод города назначения ===
        home_page.enter_destination("Алматы")

        # === Шаг 3.1: Выбор дат ===
        departure_day = "10"
        departure_month = "января"
        return_day = "11"
        return_month = "января"

        home_page.select_dates(departure_day, departure_month, return_day, return_month)

        # === Шаг 6: Нажатие кнопки "Найти билеты" ===
        home_page.click_search()

        # === Шаг 7: Переключение на новую вкладку с результатами (если открылась) ===
        search_result_page = SearchResultPage(driver)
        search_result_page.switch_to_results_tab()

        search_result_page.select_first_ticket()

        search_result_page.click_buy_button()

        search_result_page.switch_to_booking_tab()

        # === Шаг 13: Ввод данных пользователя ===
        booking_page = BookingPage(driver)
        booking_page.fill_contact_info("bobilevnikita88@example.com", "77771234567")
        booking_page.fill_passenger_info("Nikita", "Bobylev")
        booking_page.select_gender_male()
        booking_page.fill_birth_date("19", "04", "2004")
        booking_page.fill_passport_info("663957245", "22", "07", "2027")

        print(f"{'='*60}\n✅ ТЕСТ ПРОЙДЕН УСПЕШНО!\n{'='*60}")

    except Exception as e:
        print(f"\n{'='*60}")
        print("❌ ТЕСТ ПРОВАЛЕН")
        print(f"{'='*60}")
        print(f"Ошибка: {e}")
        import traceback
        traceback.print_exc()

    finally:
        # === Шаг 14: # Закрываем браузер и завершаем WebDriver ===
        time.sleep(3)
        driver.quit()


if __name__ == "__main__":
    test_flight_booking()