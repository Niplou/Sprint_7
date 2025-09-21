import allure
import pytest
from helpers.api_client import ApiClient


class TestOrdersRetrieval:
    
    @pytest.fixture(autouse=True)
    def setup(self):
        self.api_client = ApiClient()
    
    @allure.title('Проверка получения списка заказов')
    def test_list_orders_success(self):
        response = self.api_client.get_orders_list()
        
        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)