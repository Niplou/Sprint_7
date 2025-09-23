import pytest
import allure
from helpers.data_generator import OrderDataGenerator
from helpers.api_client import ApiClient


class TestOrderCreation:

    @allure.title('Проверка оформления заказа с разным набором цветов')
    @pytest.mark.parametrize('color', [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_success(self, color):
        api_client = ApiClient()
        order_generator = OrderDataGenerator()
        order_data = order_generator.generate_order_data(color)
        response = api_client.create_order(order_data)
        
        assert response.status_code == 201
        assert "track" in response.json()