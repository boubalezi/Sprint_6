from pages.base_page import BasePage
from locators.main_page import MainPageLocators


class MainPageScooter(BasePage):

    def wait_for_load_order_button_header(self):
        self.wait_until_visible(MainPageLocators.ORDER_BUTTON_HEADER)

    def click_order_button_header(self):
        self.click_element(MainPageLocators.ORDER_BUTTON_HEADER)

    def scroll_to_faq_section(self):
        self.scroll_to_element(MainPageLocators.FAQ_SECTION)

    def click_on_faq_item(self, item_number: int):
        locator = MainPageLocators.FAQ_ITEM_BY_ID(item_number)
        self.wait_until_clickable(locator)
        self.click_element(locator)

    def get_faq_dropdown_text(self, item_number: int):
        locator = MainPageLocators.FAQ_PANEL_BY_HEADING(item_number)
        return self.wait_until_visible(locator).text

    def click_on_yandex_logo(self):
        original_window = self.driver.current_window_handle
        self.click_element(MainPageLocators.YANDEX_LOGO)
        return original_window

    def click_on_samokat_logo(self):
        self.click_element(MainPageLocators.SAMOKAT_LOGO)
