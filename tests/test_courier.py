import uuid
import allure

from data import (
    COURIER_ALREADY_EXISTS_MESSAGE,
    NOT_ENOUGH_DATA_FOR_COURIER_MESSAGE
)

from helpers.helpers import create_courier


@allure.feature("Создание курьера")
@allure.title("Успешное создание курьера")
def test_create_courier_success(courier_payload):
    """Проверяет код ответа и тело успешной регистрации."""
    response = create_courier(courier_payload)

    assert response.status_code == 201
    assert response.json() == {"ok": True}


@allure.feature("Создание курьера")
@allure.title("Нельзя создать двух одинаковых курьеров")
def test_create_two_identical_couriers(courier):
    """Проверяет запрет повторной регистрации одного логина."""
    payload = {
        "login": courier[0],
        "password": courier[1],
        "firstName": courier[2]
    }

    response = create_courier(payload)

    assert response.status_code == 409
    assert COURIER_ALREADY_EXISTS_MESSAGE in response.json()["message"]


@allure.feature("Создание курьера")
@allure.title("Нельзя повторно использовать логин с другими данными")
def test_create_courier_existing_login_different_data(courier):
    """Проверяет запрет существующего логина с другим паролем и именем."""
    payload = {
        "login": courier[0],
        "password": "different_password",
        "firstName": "DifferentName"
    }

    response = create_courier(payload)

    assert response.status_code == 409
    assert COURIER_ALREADY_EXISTS_MESSAGE in response.json()["message"]


@allure.feature("Создание курьера")
@allure.title("Нельзя создать курьера без логина")
def test_create_courier_without_login():
    """Проверяет обязательность поля login."""
    payload = {
        "password": "123456",
        "firstName": "Test"
    }

    response = create_courier(payload)

    assert response.status_code == 400
    assert response.json()["message"] == NOT_ENOUGH_DATA_FOR_COURIER_MESSAGE


@allure.feature("Создание курьера")
@allure.title("Нельзя создать курьера без пароля")
def test_create_courier_without_password():
    """Проверяет обязательность поля password."""
    payload = {
        "login": f"test_{uuid.uuid4().hex}",
        "firstName": "Test"
    }

    response = create_courier(payload)

    assert response.status_code == 400
    assert response.json()["message"] == NOT_ENOUGH_DATA_FOR_COURIER_MESSAGE