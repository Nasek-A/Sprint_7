import pytest
import allure

from helpers.helpers import create_order, get_orders


@allure.feature("Создание заказа")
@allure.title("Заказ создаётся с выбранным цветом или без него")
@pytest.mark.parametrize(
    "color",
    [
        pytest.param(["BLACK"], id="black"),
        pytest.param(["GREY"], id="grey"),
        pytest.param(["BLACK", "GREY"], id="black-and-grey"),
        pytest.param(None, id="without-color")
    ]
)
def test_create_order(color, order_cleanup):
    """Проверяет создание заказа с разными вариантами цвета."""
    payload = {
        "firstName": "Иван",
        "lastName": "Иванов",
        "address": "Москва, улица Пушкина, 10",
        "metroStation": 4,
        "phone": "+7 999 123 45 67",
        "rentTime": 5,
        "deliveryDate": "2026-12-01",
        "comment": "Тестовый заказ"
    }

    if color is not None:
        payload["color"] = color

    response = create_order(payload)

    assert response.status_code == 201

    track = response.json()["track"]
    assert type(track) is int

    order_cleanup(track)


@allure.feature("Список заказов")
@allure.title("Возвращается список заказов")
def test_get_orders_list():
    """Проверяет получение списка заказов."""
    response = get_orders()

    assert response.status_code == 200
    assert "orders" in response.json()
    assert isinstance(response.json()["orders"], list)