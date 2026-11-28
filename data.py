BASE_URL = "https://qa-scooter.praktikum-services.ru"

CREATE_COURIER_URL = f"{BASE_URL}/api/v1/courier"
LOGIN_COURIER_URL = f"{BASE_URL}/api/v1/courier/login"
ORDERS_URL = f"{BASE_URL}/api/v1/orders"
CANCEL_ORDER_URL = f"{BASE_URL}/api/v1/orders/cancel"

COURIER_ALREADY_EXISTS_MESSAGE = (
    "Этот логин уже используется. Попробуйте другой."
)

COURIER_NOT_FOUND_MESSAGE = "Учетная запись не найдена"

NOT_ENOUGH_DATA_FOR_COURIER_MESSAGE = (
    "Недостаточно данных для создания учетной записи"
)

NOT_ENOUGH_DATA_FOR_LOGIN_MESSAGE = "Недостаточно данных для входа"