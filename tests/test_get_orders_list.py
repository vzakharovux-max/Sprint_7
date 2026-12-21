import allure
import requests

from urls import Urls

class TestGetOrdersList:

    @allure.title("Получение списка заказов возвращает список orders")
    def test_get_orders_list_returns_list(self):
        response = requests.get(Urls.ORDERS_URL, params={"limit": 10})

        assert response.status_code == 200
        assert isinstance(response.json().get("orders"), list)
