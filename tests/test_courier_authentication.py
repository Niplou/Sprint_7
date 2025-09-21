import allure
import pytest
from helpers.data_generator import CourierDataGenerator
from helpers.courier_manager import CourierManager


class TestCourierAuthentication:
    
    @pytest.fixture(autouse=True)
    def setup(self):
        self.courier_manager = CourierManager()
        self.data_generator = CourierDataGenerator()
    
    @allure.title('Проверка авторизации курьера с валидными данными')
    def test_courier_login_success(self, courier):
        response = courier["login_response"]
        assert response.status_code == 200
        assert "id" in response.json()
    
    @allure.title('Проверка ошибки при авторизации без обязательных полей')
    @pytest.mark.parametrize('data_method', [
        'generate_courier_without_login',
        'generate_courier_without_password'
    ])
    def test_courier_login_without_parameters_failed(self, data_method):
        courier_data = getattr(self.data_generator, data_method)()
        response = self.courier_manager.api_client.login_courier(courier_data)
        
        assert response.status_code == 400
        assert "Недостаточно данных для входа" in response.text
    
    @allure.title('Проверка ошибки при авторизации с несуществующими данными')
    def test_courier_login_with_invalid_credentials_failed(self):
        invalid_data = {"login": "nonexistent", "password": "invalid"}
        response = self.courier_manager.api_client.login_courier(invalid_data)
        
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.text