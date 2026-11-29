import allure
import requests

from data import (
    CREATE_COURIER_URL,
    LOGIN_COURIER_URL,
    ORDERS_URL,
    CANCEL_ORDER_URL
)


@allure.step("Создание курьера")
def create_courier(payload):
    return requests.post(CREATE_COURIER_URL, json=payload)


@allure.step("Авторизация курьера")
def login_courier(payload):
    return requests.post(LOGIN_COURIER_URL, json=payload)


@allure.step("Удаление курьера")
def delete_courier(courier_id):
    return requests.delete(f"{CREATE_COURIER_URL}/{courier_id}")


@allure.step("Создание заказа")
def create_order(payload):
    return requests.post(ORDERS_URL, json=payload)


@allure.step("Отмена заказа")
def cancel_order(track):
    return requests.put(
        CANCEL_ORDER_URL,
        params={"track": track}
    )


@allure.step("Получение списка заказов")
def get_orders():
    return requests.get(ORDERS_URL)