import allure
import pytest
import requests

from data import OrderData
from urls import Urls


class TestCreateOrder:

    @allure.title("Создание заказа с разными вариантами цвета: {color}")
    @pytest.mark.parametrize("color", OrderData.COLOR_VARIANTS)
    def test_create_order_with_different_colors(self, color):
        payload = OrderData.BASE_ORDER_BODY.copy()
        payload["color"] = color

        response = requests.post(Urls.ORDERS_URL, json=payload)
        track = response.json().get("track")

        assert response.status_code == 201
        assert isinstance(track, int)

        if track:
            requests.put(Urls.CANCEL_ORDER_URL, params={"track": track})
