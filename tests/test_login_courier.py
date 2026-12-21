import allure
import pytest
import requests

from data import ResponseMessages
from helpers import generate_random_string
from urls import Urls


class TestLoginCourier:

    @allure.title("Успешная авторизация курьера возвращает код 200 и id")
    def test_login_courier_success(self, created_courier):
        payload = {
            "login": created_courier["login"],
            "password": created_courier["password"]
        }
        response = requests.post(Urls.LOGIN_URL, json=payload)

        assert response.status_code == 200
        assert isinstance(response.json().get("id"), int)

    @allure.title("Ошибка авторизации при отсутствии обязательного поля (login или password)")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_courier_missing_field_returns_error(self, created_courier, missing_field):
        payload = {
            "login": created_courier["login"],
            "password": created_courier["password"]
        }
        payload[missing_field] = ""

        response = requests.post(Urls.LOGIN_URL, json=payload)

        assert response.status_code == 400
        assert response.json().get("message") == ResponseMessages.LOGIN_NOT_ENOUGH_DATA

    @allure.title("Ошибка авторизации при неверном пароле")
    def test_login_courier_wrong_password_returns_error(self, created_courier):
        payload = {
            "login": created_courier["login"],
            "password": generate_random_string(10)
        }
        response = requests.post(Urls.LOGIN_URL, json=payload)

        assert response.status_code == 404
        assert response.json().get("message") == ResponseMessages.LOGIN_NOT_FOUND

    @allure.title("Ошибка авторизации под несуществующим пользователем")
    def test_login_nonexistent_courier_returns_error(self):
        payload = {
            "login": generate_random_string(12),
            "password": generate_random_string(12)
        }
        response = requests.post(Urls.LOGIN_URL, json=payload)

        assert response.status_code == 404
        assert response.json().get("message") == ResponseMessages.LOGIN_NOT_FOUND
