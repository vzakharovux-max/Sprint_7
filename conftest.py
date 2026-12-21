import pytest
import requests

from helpers import delete_courier_by_credentials, generate_courier_data
from urls import Urls

@pytest.fixture
def courier_payload():
    payload = generate_courier_data()
    yield payload
    delete_courier_by_credentials(payload["login"], payload["password"])

@pytest.fixture
def created_courier():
    payload = generate_courier_data()
    requests.post(Urls.COURIER_URL, json=payload)
    yield payload
    delete_courier_by_credentials(payload["login"], payload["password"])
