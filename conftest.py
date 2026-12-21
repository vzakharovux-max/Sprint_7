import time
import pytest
import requests

from helpers import generate_courier_data
from urls import Urls

def _delete_courier_by_credentials(login, password):
    for _ in range(3):
        login_response = requests.post(
            Urls.LOGIN_URL,
            json={"login": login, "password": password}
        )
        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
            if courier_id:
                requests.delete(f"{Urls.COURIER_URL}/{courier_id}")
            break
        elif login_response.status_code == 404:
            break
        time.sleep(1)

@pytest.fixture
def courier_payload():
    payload = generate_courier_data()
    yield payload
    _delete_courier_by_credentials(payload["login"], payload["password"])

@pytest.fixture
def created_courier():
    payload = generate_courier_data()
    for _ in range(3):
        response = requests.post(Urls.COURIER_URL, json=payload)
        if response.status_code == 201:
            break
        time.sleep(1)
    yield payload
    _delete_courier_by_credentials(payload["login"], payload["password"])
