from selenium.webdriver.common.by import By


class OrderPageLocators:
    NAME_FIELD = (
        By.XPATH,
        "//*[contains(@class, 'Input_InputContainer')]//input[@placeholder='* Имя']",
    )
    LAST_NAME_FIELD = (
        By.XPATH,
        "//*[contains(@class, 'Input_InputContainer')]//input[@placeholder='* Фамилия']",
    )
    ADDRESS_FIELD = (
        By.XPATH,
        "//*[contains(@class, 'Input_InputContainer')]//input[@placeholder='* Адрес: куда привезти заказ']",
    )
    METRO_STATION_FIELD = (
        By.XPATH,
        "//div[contains(@class, 'select-search__value')]/input[@placeholder='* Станция метро']",
    )
    PHONE_FIELD = (
        By.XPATH,
        "//*[contains(@class, 'Input_InputContainer')]//input[@placeholder='* Телефон: на него позвонит курьер']",
    )
    STATION_ITEM = (
        By.XPATH,
        "//div[contains(@class, 'select-search')]//div[contains(text(), 'Бульвар Рокоссовского')]",
    )
    NEXT_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'Order_NextButton')]/button[text()='Далее']",
    )
    DELIVERY_DATE_FIELD = (
        By.XPATH,
        "//*[contains(@class, 'react-datepicker__input-container')]//input[@placeholder='* Когда привезти самокат']",
    )
    CALENDAR = (
        By.XPATH,
        "//div[contains(@class,'react-datepicker__day') and text()='1']",
    )
    RENT_PERIOD_FIELD = By.CLASS_NAME, "Dropdown-root"
    RENT_PERIOD_ITEM = By.XPATH, "//div[@class='Dropdown-option' and text()='сутки']"
    SCOOTER_COLOR_CHECKBOX = By.ID, "black"
    COMMENT_FIELD = (
        By.XPATH,
        "//*[contains(@class, 'Input_InputContainer')]//input[@placeholder='Комментарий для курьера']",
    )
    ORDER_BUTTON_FORM = (
        By.XPATH,
        "//div[contains(@class, 'Order_Buttons')]/button[text()='Заказать']",
    )
    APPROVE_BUTTON_FORM = (
        By.XPATH,
        "//div[contains(@class, 'Order_Buttons')]/button[text()='Да']",
    )
    CHECK_ORDER_STATUS_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'Order_NextButton')]/button[text()='Посмотреть статус']",
    )
    ORDER_SUCCESS_MODAL = (
        By.XPATH,
        "//div[contains(@class, 'Order_ModalHeader') and contains(text(), 'Заказ оформлен')]",
    )
    COOKIE_BUTTON = By.ID, "rcc-confirm-button"
