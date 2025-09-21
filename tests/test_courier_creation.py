import allure
import pytest
from helpers.data_generator import CourierDataGenerator
from helpers.courier_manager import CourierManager


class TestCourierCreation:
    
    @pytest.fixture(autouse=True)
    def setup(self):
        self.courier_manager = CourierManager()
        self.data_generator = CourierDataGenerator()
    
    @allure.title('Проверка создания нового курьера')
    def test_registration_courier_success(self, courier):
        response = courier["creation_response"]
        assert response.status_code == 201
        assert response.json() == {"ok": True}
    
    @allure.title('Проверка ошибки при создании двух одинаковых курьеров')
    def test_registration_double_courier_failed(self, courier):
        courier_data = courier["courier_data"]
        response = self.courier_manager.api_client.create_courier(courier_data)
        
        assert response.status_code == 409
        assert "Этот логин уже используется" in response.text
    
    @allure.title('Проверка ошибки при создании курьера без обязательных полей')
    @pytest.mark.parametrize('data_method', [
        'generate_courier_without_login',
        'generate_courier_without_password'
    ])
    def test_courier_registration_without_parameters_failed(self, data_method):
        courier_data = getattr(self.data_generator, data_method)()
        response = self.courier_manager.api_client.create_courier(courier_data)
        
        assert response.status_code == 400
        assert "Недостаточно данных для создания учетной записи" in response.text