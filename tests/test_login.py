import pytest
import allure

from data import (
    COURIER_NOT_FOUND_MESSAGE,
    NOT_ENOUGH_DATA_FOR_LOGIN_MESSAGE
)

from helpers.api import login_courier


@allure.feature("Авторизация курьера")
class TestCourierLogin:

    @allure.title("Курьер может успешно авторизоваться")
    def test_login_courier_success(self, courier):
        """Проверяет успешную авторизацию и получение числового ID."""
        payload = {
            "login": courier[0],
            "password": courier[1]
        }
        response = login_courier(payload)

        assert response.status_code == 200
        assert type(response.json()["id"]) is int

    @allure.title("Нельзя войти с неправильным паролем")
    def test_login_courier_wrong_password(self, courier):
        """Проверяет ошибку при неправильном пароле."""
        payload = {
            "login": courier[0],
            "password": "wrong_password"
        }
        response = login_courier(payload)

        assert response.status_code == 404
        assert response.json()["message"] == COURIER_NOT_FOUND_MESSAGE

    @allure.title("Нельзя войти с несуществующим логином")
    def test_login_courier_wrong_login(self):
        """Проверяет авторизацию несуществующего пользователя."""
        payload = {
            "login": "nonexistent_courier_987654",
            "password": "123456"
        }
        response = login_courier(payload)

        assert response.status_code == 404
        assert response.json()["message"] == COURIER_NOT_FOUND_MESSAGE

    @allure.title("Нельзя войти без логина")
    def test_login_courier_without_login(self, courier):
        """Проверяет обязательность поля login."""
        payload = {
            "password": courier[1]
        }
        response = login_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == NOT_ENOUGH_DATA_FOR_LOGIN_MESSAGE

    @allure.title("Нельзя войти без пароля")
    @pytest.mark.xfail(
        reason="Сервис возвращает 504 вместо ожидаемого 400",
        strict=False
    )
    def test_login_courier_without_password(self, courier):
        """Проверяет обязательность поля password."""
        payload = {
            "login": courier[0]
        }
        response = login_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == NOT_ENOUGH_DATA_FOR_LOGIN_MESSAGE