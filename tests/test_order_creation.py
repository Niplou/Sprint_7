import allure
import pytest
from helpers.data_generator import OrderDataGenerator
from helpers.api_client import ApiClient


class TestOrderCreation:
    
    @pytest.fixture(autouse=True)
    def setup(self):
        self.api_client = ApiClient()
        self.order_generator = OrderDataGenerator()
    
    @allure.title('Проверка оформления заказа с разным набором цветов')
    @pytest.mark.parametrize('color', [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_success(self, color):
        order_data = self.order_generator.generate_order_data(color)
        response = self.api_client.create_order(order_data)
        
        assert response.status_code == 201
        assert "track" in response.json()