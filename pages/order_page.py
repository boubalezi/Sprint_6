from pages.base_page import BasePage
from locators.main_page import MainPageLocators
from locators.order_page import OrderPageLocators
from src.data import UserData


class OrderScooterPage(BasePage):
    def wait_for_load_order_button_header(self):
        self.wait_until_visible(MainPageLocators.ORDER_BUTTON_HEADER)

    def click_order_button_header(self):
        self.click_element(MainPageLocators.ORDER_BUTTON_HEADER)

    def click_order_button_footer(self):
        self.click_element(MainPageLocators.ORDER_BUTTON_FOOTER)

    def wait_for_order_form_visible(self):
        self.wait_until_visible(OrderPageLocators.NAME_FIELD)

    def click_aprove_cookie(self):
        self.click_element(OrderPageLocators.COOKIE_BUTTON)

    def fill_user_info(self):
        name = UserData.generate_name()
        last_name = UserData.generate_last_name()
        address = UserData.generate_address()
        phone = UserData.generate_phone()

        self.enter_text(OrderPageLocators.NAME_FIELD, name)
        self.enter_text(OrderPageLocators.LAST_NAME_FIELD, last_name)
        self.enter_text(OrderPageLocators.ADDRESS_FIELD, address)
        self.click_element(OrderPageLocators.METRO_STATION_FIELD)
        self.click_element(OrderPageLocators.STATION_ITEM)
        self.enter_text(OrderPageLocators.PHONE_FIELD, phone)
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    def fill_delivery_info(self, with_comment=False, comment_text=None):
        self.click_element(OrderPageLocators.DELIVERY_DATE_FIELD)
        self.click_element(OrderPageLocators.CALENDAR)
        self.click_element(OrderPageLocators.RENT_PERIOD_FIELD)
        self.click_element(OrderPageLocators.RENT_PERIOD_ITEM)
        self.click_element(OrderPageLocators.SCOOTER_COLOR_CHECKBOX)

        if with_comment and comment_text:
            self.enter_text(OrderPageLocators.COMMENT_FIELD, comment_text)
        
        self.wait_until_visible(OrderPageLocators.ORDER_BUTTON_FORM)

    def confirm_order(self):
        self.click_element(OrderPageLocators.ORDER_BUTTON_FORM)
        self.wait_until_visible(OrderPageLocators.APPROVE_BUTTON_FORM)
        self.click_element(OrderPageLocators.APPROVE_BUTTON_FORM)

    def get_order_success_text(self):
        modal = self.wait_until_visible(OrderPageLocators.ORDER_SUCCESS_MODAL)
        return modal.text
