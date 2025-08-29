import allure
from src.data import Urls
from pages.main_page import MainPageScooter


class TestMainPageElements:

    @allure.title("Проверка открытия Дзена через лого Яндекс")
    @allure.description(
        "На странице ищем логотип Яндекс, кликаем на него и проверяем, что в новом окне через редирект откроется главная страница Дзена"
    )
    def test_yandex_logo_redirection(self, driver):
        main_page = MainPageScooter(driver)
        main_page.wait_for_load_order_button_header()
        original_window = main_page.click_on_yandex_logo()
        main_page.switch_to_new_window(original_window, url_contains="dzen.ru")
        assert "dzen.ru" in main_page.get_current_url()


    @allure.title("Проверка открытия главной страницы через лого Самокат")
    @allure.description(
        'На странице ищем логотип Самоката, кликаем на него и проверяем, что открывается главная страница сервиса "Самокат"'
    )
    def test_samokat_logo_redirection(self, driver):
        samokat_logo = MainPageScooter(driver)
        samokat_logo.wait_for_load_order_button_header()
        samokat_logo.click_order_button_header()
        samokat_logo.click_on_samokat_logo()
        assert Urls.BASE_URL in samokat_logo.get_current_url()
