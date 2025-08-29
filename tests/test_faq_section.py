import allure
import pytest
from pages.main_page import MainPageScooter
from src.data import FAQ_DROPDOWN_TEST_DATA


class TestFaqSection:

    @allure.title("Проверка ответов в FAQ секции")
    @allure.description(
        "Проверяем, что каждый ответ в dropdown в FAQ секции соответствует вопросу"
    )
    @pytest.mark.parametrize("item_number, expected_text", FAQ_DROPDOWN_TEST_DATA)
    def test_faq_item_text(self, driver, item_number, expected_text):

        faq_page = MainPageScooter(driver)
        faq_page.wait_for_load_order_button_header()
        faq_page.scroll_to_faq_section()
        faq_page.click_on_faq_item(item_number)
        item_text = faq_page.get_faq_dropdown_text(item_number)

        assert (
            item_text == expected_text
        ), f"FAQ dropdown item {item_number} have a text {expected_text}"
