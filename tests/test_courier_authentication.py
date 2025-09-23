import allure
import pytest
from helpers.data_generator import CourierDataGenerator
from helpers.courier_manager import CourierManager
from messages import CourierMessages


class TestCourierAuthentication:

    @allure.title('Проверка авторизации курьера с валидными данными')
    def test_courier_login_success(self, courier):
        courier_manager = CourierManager()
        response = courier["login_response"]
        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title('Проверка ошибки при авторизации без обязательных полей')
    @pytest.mark.parametrize('data_method', [
        'generate_courier_without_login',
        'generate_courier_without_password'
    ])
    def test_courier_login_without_parameters_failed(self, data_method):
        courier_manager = CourierManager()
        data_generator = CourierDataGenerator()
        
        courier_data = getattr(data_generator, data_method)()
        response = courier_manager.api_client.login_courier(courier_data)
        
        assert response.status_code == 400
        assert CourierMessages.INSUFFICIENT_DATA_FOR_LOGIN in response.text

    @allure.title('Проверка ошибки при авторизации с несуществующими данными')
    def test_courier_login_with_invalid_credentials_failed(self):
        courier_manager = CourierManager()
        invalid_data = {"login": "nonexistent", "password": "invalid"}
        response = courier_manager.api_client.login_courier(invalid_data)
        
        assert response.status_code == 404
        assert CourierMessages.ACCOUNT_NOT_FOUND in response.text