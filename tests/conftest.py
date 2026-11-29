import pytest

from helpers.helpers import generate_courier_payload
from helpers.api import (
    create_courier,
    login_courier,
    delete_courier,
    cancel_order
)


@pytest.fixture
def courier_payload():
    """Готовит данные курьера и удаляет его после теста."""
    payload = generate_courier_payload()
    cleanup_payload = payload.copy()

    yield payload

    response = login_courier({
        "login": cleanup_payload["login"],
        "password": cleanup_payload["password"]
    })

    if response.status_code == 200:
        courier_id = response.json()["id"]
        delete_courier(courier_id)


@pytest.fixture
def courier():
    """Создаёт курьера и удаляет его после теста."""
    payload = generate_courier_payload()
    create_courier(payload)

    yield [
        payload["login"],
        payload["password"],
        payload["firstName"]
    ]

    response = login_courier({
        "login": payload["login"],
        "password": payload["password"]
    })

    if response.status_code == 200:
        courier_id = response.json()["id"]
        delete_courier(courier_id)


@pytest.fixture
def order_cleanup():
    """Отменяет созданные заказы после завершения теста."""
    tracks = []

    yield tracks.append

    for track in tracks:
        cancel_order(track)