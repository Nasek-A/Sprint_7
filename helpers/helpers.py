import random
import string

import requests

from data import (
    CREATE_COURIER_URL,
    LOGIN_COURIER_URL,
    ORDERS_URL,
    CANCEL_ORDER_URL
)


def generate_random_string(length=10):
    """Генерирует случайную строку из букв нижнего регистра."""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def generate_courier_payload():
    """Генерирует данные нового курьера."""
    return {
        "login": generate_random_string(),
        "password": generate_random_string(),
        "firstName": generate_random_string()
    }


def create_courier(payload):
    """Отправляет запрос на создание курьера."""
    return requests.post(CREATE_COURIER_URL, json=payload)


def register_new_courier_and_return_login_password():
    """Создаёт курьера и возвращает его логин, пароль и имя."""
    payload = generate_courier_payload()
    response = create_courier(payload)

    if response.status_code == 201:
        return [
            payload["login"],
            payload["password"],
            payload["firstName"]
        ]

    return []


def login_courier(login=None, password=None):
    """Авторизует курьера с переданными полями."""
    payload = {}

    if login is not None:
        payload["login"] = login

    if password is not None:
        payload["password"] = password

    return requests.post(LOGIN_COURIER_URL, json=payload)


def delete_courier(courier_id):
    """Удаляет курьера по его ID."""
    return requests.delete(f"{CREATE_COURIER_URL}/{courier_id}")


def create_order(payload):
    """Создаёт заказ."""
    return requests.post(ORDERS_URL, json=payload)


def cancel_order(track):
    """Отменяет заказ по трек-номеру."""
    return requests.put(
        CANCEL_ORDER_URL,
        params={"track": track}
    )


def get_orders():
    """Получает список заказов."""
    return requests.get(ORDERS_URL)