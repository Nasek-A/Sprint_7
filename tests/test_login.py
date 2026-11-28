import pytest
import allure

from data import (
    COURIER_NOT_FOUND_MESSAGE,
    NOT_ENOUGH_DATA_FOR_LOGIN_MESSAGE
)

from helpers.helpers import login_courier


@allure.feature("Авторизация курьера")
@allure.title("Курьер может успешно авторизоваться")
def test_login_courier_success(courier):
    """Проверяет успешную авторизацию и получение числового ID."""
    response = login_courier(courier[0], courier[1])

    assert response.status_code == 200
    assert type(response.json()["id"]) is int


@allure.feature("Авторизация курьера")
@allure.title("Нельзя войти с неправильным паролем")
def test_login_courier_wrong_password(courier):
    """Проверяет ошибку при неправильном пароле."""
    response = login_courier(courier[0], "wrong_password")

    assert response.status_code == 404
    assert response.json()["message"] == COURIER_NOT_FOUND_MESSAGE


@allure.feature("Авторизация курьера")
@allure.title("Нельзя войти с несуществующим логином")
def test_login_courier_wrong_login():
    """Проверяет авторизацию несуществующего пользователя."""
    response = login_courier(
        "nonexistent_courier_987654",
        "123456"
    )

    assert response.status_code == 404
    assert response.json()["message"] == COURIER_NOT_FOUND_MESSAGE


@allure.feature("Авторизация курьера")
@allure.title("Нельзя войти без логина")
def test_login_courier_without_login(courier):
    """Проверяет обязательность поля login."""
    response = login_courier(password=courier[1])

    assert response.status_code == 400
    assert response.json()["message"] == NOT_ENOUGH_DATA_FOR_LOGIN_MESSAGE


@allure.feature("Авторизация курьера")
@allure.title("Нельзя войти без пароля")
@pytest.mark.xfail(
    reason="Сервис возвращает 504 вместо ожидаемого 400",
    strict=False
)
def test_login_courier_without_password(courier):
    """Проверяет обязательность поля password."""
    response = login_courier(login=courier[0])

    assert response.status_code == 400
    assert response.json()["message"] == NOT_ENOUGH_DATA_FOR_LOGIN_MESSAGE