import allure
from pages.order_page import OrderScooterPage
from src.data import UserData


class TestOrderForm:

    @allure.title("Проверка заказа самоката из header")
    @allure.description(
        'Проверяем возможность клика по кнопке "Заказать" в header и заказа самоката'
    )
    def test_order_from_header(self, driver):
        order_form = OrderScooterPage(driver)
        order_form.wait_for_load_order_button_header()
        order_form.click_order_button_header()
        order_form.wait_for_order_form_visible()
        order_form.click_aprove_cookie()
        order_form.fill_user_info()
        order_form.fill_delivery_info()
        order_form.confirm_order()
        success_order_text = order_form.get_order_success_text()
        assert "Заказ оформлен" in success_order_text

    @allure.title('Проверка заказа самоката из секции "Как это работает"')
    @allure.description(
        'Проверяем возможность клика по кнопке "Заказать" в середине страницы и заказа самоката'
    )
    def test_order_from_footer(self, driver, comment_text=UserData.COMMENT):
        order_form = OrderScooterPage(driver)
        order_form.wait_for_load_order_button_header()
        order_form.click_aprove_cookie()
        order_form.click_order_button_footer()
        order_form.wait_for_order_form_visible()
        order_form.fill_user_info()
        order_form.fill_delivery_info(with_comment=True, comment_text=comment_text)
        order_form.confirm_order()
        success_order_text = order_form.get_order_success_text()
        assert "Заказ оформлен" in success_order_text
