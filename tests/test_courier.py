import uuid
import allure

from data import (
    COURIER_ALREADY_EXISTS_MESSAGE,
    NOT_ENOUGH_DATA_FOR_COURIER_MESSAGE
)

from helpers.api import create_courier


@allure.feature("Создание курьера")
class TestCourierCreate:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self, courier_payload):
        """Проверяет успешную регистрацию курьера."""
        response = create_courier(courier_payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_two_identical_couriers(self, courier):
        """Проверяет запрет повторной регистрации одного логина."""
        payload = {
            "login": courier[0],
            "password": courier[1],
            "firstName": courier[2]
        }

        response = create_courier(payload)

        assert response.status_code == 409
        assert COURIER_ALREADY_EXISTS_MESSAGE in response.json()["message"]

    @allure.title("Нельзя повторно использовать логин с другими данными")
    def test_create_courier_existing_login_different_data(self, courier):
        """Проверяет запрет существующего логина с другими данными."""
        payload = {
            "login": courier[0],
            "password": "different_password",
            "firstName": "DifferentName"
        }

        response = create_courier(payload)

        assert response.status_code == 409
        assert COURIER_ALREADY_EXISTS_MESSAGE in response.json()["message"]

    @allure.title("Нельзя создать курьера без логина")
    def test_create_courier_without_login(self):
        """Проверяет обязательность поля login."""
        payload = {
            "password": "123456",
            "firstName": "Test"
        }

        response = create_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == NOT_ENOUGH_DATA_FOR_COURIER_MESSAGE

    @allure.title("Нельзя создать курьера без пароля")
    def test_create_courier_without_password(self):
        """Проверяет обязательность поля password."""
        payload = {
            "login": f"test_{uuid.uuid4().hex}",
            "firstName": "Test"
        }

        response = create_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == NOT_ENOUGH_DATA_FOR_COURIER_MESSAGE