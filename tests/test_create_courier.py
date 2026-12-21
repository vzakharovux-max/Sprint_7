import allure
import pytest
import requests

from data import ResponseMessages
from helpers import generate_random_string
from urls import Urls


class TestCreateCourier:

    @allure.title("Успешное создание курьера с валидными данными")
    def test_create_courier_success(self, courier_payload):
        response = requests.post(Urls.COURIER_URL, json=courier_payload)

        assert response.status_code == 201
        assert response.json() == ResponseMessages.COURIER_CREATED

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier_returns_error(self, created_courier):
        response = requests.post(Urls.COURIER_URL, json=created_courier)

        assert response.status_code == 409
        assert response.json().get("message") == ResponseMessages.COURIER_DUPLICATE

    @allure.title("Ошибка при создании курьера без обязательного поля (login или password)")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_required_field_returns_error(self, courier_payload, missing_field):
        payload = courier_payload.copy()
        del payload[missing_field]

        response = requests.post(Urls.COURIER_URL, json=payload)

        assert response.status_code == 400
        assert response.json().get("message") == ResponseMessages.COURIER_NOT_ENOUGH_DATA

    @allure.title("Ошибка при создании курьера с уже существующим логином")
    def test_create_courier_existing_login_returns_error(self, created_courier):
        payload_with_same_login = {
            "login": created_courier["login"],
            "password": generate_random_string(10),
            "firstName": generate_random_string(10)
        }
        response = requests.post(Urls.COURIER_URL, json=payload_with_same_login)

        assert response.status_code == 409
        assert response.json().get("message") == ResponseMessages.COURIER_DUPLICATE
