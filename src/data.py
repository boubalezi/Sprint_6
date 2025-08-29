from faker import Faker
import random

fake = Faker("ru_RU")
CITIES = ["Москва", "Санкт-Петербург", "Казань"]
STREETS = ["Ленина", "Пушкина", "Бульвар Рокоссовского"]


class Urls:
    BASE_URL = "https://qa-scooter.praktikum-services.ru/"
    ORDER_PAGE = f"{BASE_URL}order"
    DZEN_URL = "https://dzen.ru/?yredirect=true"


class UserData:
    @staticmethod
    def generate_name():
        return fake.first_name()

    @staticmethod
    def generate_last_name():
        return fake.last_name()

    @staticmethod
    @staticmethod
    def generate_address():
        city = random.choice(CITIES)
        street = random.choice(STREETS)
        house_number = random.randint(1, 100)
        return f"{city}, {street}, д. {house_number}"

    @staticmethod
    def generate_phone():
        return "+7" + "".join(fake.random_choices(elements="0123456789", length=10))

    EMAIL = "test1000500@gmail.com"
    PASSWORD = "100500"
    NAME = generate_name()
    LAST_NAME = generate_last_name()
    ADDRESS = generate_address()
    PHONE_NUMBER = generate_phone()
    COMMENT = "Буду ждать"


FAQ_DROPDOWN_TEST_DATA = [
    (0, "Сутки — 400 рублей. Оплата курьеру — наличными или картой."),
    (
        1,
        "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.",
    ),
    (
        2,
        "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.",
    ),
    (3, "Только начиная с завтрашнего дня. Но скоро станем расторопнее."),
    (
        4,
        "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.",
    ),
    (
        5,
        "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.",
    ),
    (
        6,
        "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.",
    ),
    (7, "Да, обязательно. Всем самокатов! И Москве, и Московской области."),
]
