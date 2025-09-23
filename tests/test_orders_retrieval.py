import pytest
import allure
from helpers.api_client import ApiClient


class TestOrdersRetrieval:

    @allure.title('Проверка получения списка заказов')
    def test_list_orders_success(self):
        api_client = ApiClient()
        response = api_client.get_orders_list()
        
        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)