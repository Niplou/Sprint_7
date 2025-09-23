import pytest
import allure
from helpers.courier_manager import CourierManager
from messages import CourierMessages


class TestCourierManagement:

    @allure.title('Проверка успешного удаления курьера')
    def test_delete_courier_success(self, courier_for_deletion):
        courier_manager = CourierManager()
        response = courier_manager.api_client.delete_courier(
            courier_for_deletion["courier_id"]
        )
        
        assert response.status_code == 200
        assert response.text == CourierMessages.DELETION_SUCCESS

    @allure.title('Проверка удаления курьера с несуществующим ID')
    def test_delete_courier_invalid_id_failed(self):
        courier_manager = CourierManager()
        response = courier_manager.api_client.delete_courier("123456")
        
        assert response.status_code == 404
        assert CourierMessages.COURIER_NOT_FOUND in response.text

    @allure.title('Проверка удаления курьера без ID')
    def test_delete_courier_none_id_failed(self):
        courier_manager = CourierManager()
        response = courier_manager.api_client.delete_courier(None)
        
        assert response.status_code == 500
        assert "invalid input syntax" in response.text.lower()