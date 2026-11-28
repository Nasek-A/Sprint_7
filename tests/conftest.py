import pytest

from helpers.helpers import (
    generate_courier_payload,
    register_new_courier_and_return_login_password,
    login_courier,
    delete_courier,
    cancel_order
)


@pytest.fixture
def courier_payload():
    """Готовит данные курьера и удаляет его после теста, если он создан."""
    payload = generate_courier_payload()

    yield payload

    response = login_courier(
        login=payload["login"],
        password=payload["password"]
    )

    if response.status_code == 200:
        courier_id = response.json()["id"]
        delete_response = delete_courier(courier_id)

        assert delete_response.status_code == 200
        assert delete_response.json() == {"ok": True}


@pytest.fixture
def courier():
    """Создаёт курьера и удаляет его после теста."""
    login_pass = register_new_courier_and_return_login_password()

    assert login_pass, "Не удалось зарегистрировать курьера"

    yield login_pass

    response = login_courier(
        login=login_pass[0],
        password=login_pass[1]
    )

    if response.status_code == 200:
        courier_id = response.json()["id"]
        delete_response = delete_courier(courier_id)

        assert delete_response.status_code == 200
        assert delete_response.json() == {"ok": True}


@pytest.fixture
def order_cleanup():
    """Отменяет созданные заказы после завершения теста."""
    tracks = []

    yield tracks.append

    for track in tracks:
        response = cancel_order(track)
        assert response.status_code == 200
        assert response.json() == {"ok": True}