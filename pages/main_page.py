from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators.main_page import MainPageLocators


class MainPageScooter:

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

    def scroll_to_faq_section(self):
        section = WebDriverWait(self.driver, 10).until(
            expected_conditions.presence_of_element_located(
                (MainPageLocators.FAQ_SECTION)
            )
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", section
        )

    def click_on_faq_item(self, item_number: int):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(
                (MainPageLocators.FAQ_ITEM_BY_ID(item_number))
            )
        )
        self.driver.find_element(*MainPageLocators.FAQ_ITEM_BY_ID(item_number)).click()

    def get_faq_dropdown_text(self, item_number: int):
        dropdown_item = WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(
                (MainPageLocators.FAQ_PANEL_BY_HEADING(item_number))
            )
        )
        return dropdown_item.text

    def click_on_yandex_logo(self):
        original_window = self.driver.current_window_handle
        self.driver.find_element(*MainPageLocators.YANDEX_LOGO).click()

        WebDriverWait(self.driver, 10).until(
            expected_conditions.number_of_windows_to_be(2)
        )

        for handle in self.driver.window_handles:
            if handle != original_window:
                self.driver.switch_to.window(handle)
                break

        WebDriverWait(self.driver, 10).until(
            expected_conditions.url_contains("dzen.ru")
        )

    def click_on_samokat_logo(self):
        self.driver.find_element(*MainPageLocators.SAMOKAT_LOGO).click()
