from selenium.webdriver.common.by import By


class MainPageLocators:
    ORDER_BUTTON_HEADER = (
        By.XPATH,
        "//div[contains(@class, 'Header_Nav')]/button[text()='Заказать']",
    )
    ORDER_BUTTON_FOOTER = (
        By.XPATH,
        "//div[contains(@class, 'Home_FinishButton')]/button[text()='Заказать']",
    )
    YANDEX_LOGO = By.XPATH, "//div[contains(@class, 'Header_Logo')]//img[@alt='Yandex']"
    SAMOKAT_LOGO = (
        By.XPATH,
        "//div[contains(@class, 'Header_Logo')]//img[@alt='Scooter']",
    )
    FAQ_SECTION = By.XPATH, "//*[contains(@class, 'Home_FourPart')]"

    @staticmethod
    def FAQ_ITEM_BY_ID(item_number: int):
        return (
            By.XPATH,
            f"//div[@id='accordion__heading-{item_number}' and contains(@class,'accordion__button')]",
        )

    @staticmethod
    def FAQ_PANEL_BY_HEADING(item_number: int):
        return (
            By.XPATH,
            f"//div[@data-accordion-component='AccordionItemPanel' and @aria-labelledby='accordion__heading-{item_number}']",
        )
