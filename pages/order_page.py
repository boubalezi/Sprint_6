from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators.main_page import MainPageLocators
from locators.order_page import OrderPageLocators
from src.data import UserData


class OrderScooterPage:
    def __init__(self, driver):
        self.driver = driver

    def wait_for_load_order_button_header(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                MainPageLocators.ORDER_BUTTON_HEADER
            )
        )

    def click_order_button_header(self):
        self.driver.find_element(*MainPageLocators.ORDER_BUTTON_HEADER).click()

    def click_order_button_footer(self):
        self.driver.find_element(*MainPageLocators.ORDER_BUTTON_FOOTER).click()

    def wait_for_order_form_visible(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                OrderPageLocators.NAME_FIELD
            )
        )

    def click_aprove_cookie(self):
        self.driver.find_element(*OrderPageLocators.COOKIE_BUTTON).click()

    def fill_user_info(self):
        name = UserData.generate_name()
        last_name = UserData.generate_last_name()
        address = UserData.generate_address()
        phone = UserData.generate_phone()

        self.driver.find_element(*OrderPageLocators.NAME_FIELD).send_keys(name)
        self.driver.find_element(*OrderPageLocators.LAST_NAME_FIELD).send_keys(
            last_name
        )
        self.driver.find_element(*OrderPageLocators.ADDRESS_FIELD).send_keys(address)
        self.driver.find_element(*OrderPageLocators.METRO_STATION_FIELD).click()
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(OrderPageLocators.STATION_ITEM)
        )
        self.driver.find_element(*OrderPageLocators.STATION_ITEM).click()
        self.driver.find_element(*OrderPageLocators.PHONE_FIELD).send_keys(phone)
        self.driver.find_element(*OrderPageLocators.NEXT_BUTTON).click()

    def fill_delivery_info(self, with_comment=False, comment_text=None):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                OrderPageLocators.DELIVERY_DATE_FIELD
            )
        )
        self.driver.find_element(*OrderPageLocators.DELIVERY_DATE_FIELD).click()
        self.driver.find_element(*OrderPageLocators.CALENDAR).click()
        self.driver.find_element(*OrderPageLocators.RENT_PERIOD_FIELD).click()
        self.driver.find_element(*OrderPageLocators.RENT_PERIOD_ITEM).click()
        self.driver.find_element(*OrderPageLocators.SCOOTER_COLOR_CHECKBOX).click()

        if with_comment and comment_text:
            self.driver.find_element(*OrderPageLocators.COMMENT_FIELD).send_keys(
                comment_text
            )

        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                OrderPageLocators.ORDER_BUTTON_FORM
            )
        )

    def confirm_order(self):
        self.driver.find_element(*OrderPageLocators.ORDER_BUTTON_FORM).click()

        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                OrderPageLocators.APPROVE_BUTTON_FORM
            )
        )

        self.driver.find_element(*OrderPageLocators.APPROVE_BUTTON_FORM).click()

    def get_order_success_text(self):
        modal = WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(
                OrderPageLocators.ORDER_SUCCESS_MODAL
            )
        )
        return modal.text
