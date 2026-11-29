import pytest
import allure

from helpers.api import create_order, get_orders


@allure.feature("Создание заказа")
class TestOrders:

    @allure.title("Заказ создаётся с выбранным цветом или без него")
    @pytest.mark.parametrize(
        "color",
        [
            pytest.param(["BLACK"], id="black"),
            pytest.param(["GREY"], id="grey"),
            pytest.param(["BLACK", "GREY"], id="black-and-grey"),
            pytest.param([], id="without-color")
        ]
    )
    def test_create_order(self, color, order_cleanup):
        """Проверяет создание заказа с разными вариантами цвета."""
        payload = {
            "firstName": "Иван",
            "lastName": "Иванов",
            "address": "Москва, улица Пушкина, 10",
            "metroStation": 4,
            "phone": "+7 999 123 45 67",
            "rentTime": 5,
            "deliveryDate": "2026-12-01",
            "comment": "Тестовый заказ",
            "color": color
        }

        response = create_order(payload)

        assert response.status_code == 201

        track = response.json()["track"]
        assert type(track) is int

        order_cleanup(track)


@allure.feature("Список заказов")
class TestOrdersList:

    @allure.title("Возвращается список заказов")
    def test_get_orders_list(self):
        """Проверяет получение списка заказов."""
        response = get_orders()

        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)