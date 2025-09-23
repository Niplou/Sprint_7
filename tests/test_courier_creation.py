import allure
import pytest
from helpers.data_generator import CourierDataGenerator
from helpers.courier_manager import CourierManager
from messages import CourierMessages


class TestCourierCreation:

    @allure.title('Проверка создания нового курьера')
    def test_registration_courier_success(self, courier):
        response = courier["creation_response"]
        assert response.status_code == 201
        assert response.text == CourierMessages.CREATION_SUCCESS

    @allure.title('Проверка ошибки при создании двух одинаковых курьеров')
    def test_registration_double_courier_failed(self, courier):
        courier_manager = CourierManager()
        courier_data = courier["courier_data"]
        response = courier_manager.api_client.create_courier(courier_data)
        
        assert response.status_code == 409
        assert CourierMessages.LOGIN_ALREADY_EXISTS in response.text

    @allure.title('Проверка ошибки при создании курьера без обязательных полей')
    @pytest.mark.parametrize('data_method', [
        'generate_courier_without_login',
        'generate_courier_without_password'
    ])
    def test_courier_registration_without_parameters_failed(self, data_method):
        courier_manager = CourierManager()
        data_generator = CourierDataGenerator()
        
        courier_data = getattr(data_generator, data_method)()
        response = courier_manager.api_client.create_courier(courier_data)
        
        assert response.status_code == 400
        assert CourierMessages.INSUFFICIENT_DATA_FOR_CREATION in response.text