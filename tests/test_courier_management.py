import allure
import pytest
from helpers.courier_manager import CourierManager


class TestCourierManagement:
    
    @pytest.fixture(autouse=True)
    def setup(self):
        self.courier_manager = CourierManager()
    
    @allure.title('Проверка успешного удаления курьера')
    def test_delete_courier_success(self, courier_for_deletion):
        response = self.courier_manager.api_client.delete_courier(
            courier_for_deletion["courier_id"]
        )
        
        assert response.status_code == 200
        assert response.json() == {"ok": True}
    
    @allure.title('Проверка удаления курьера с несуществующим ID')
    def test_delete_courier_invalid_id_failed(self):
        response = self.courier_manager.api_client.delete_courier("123456")
        
        assert response.status_code == 404
        assert "Курьера с таким id нет" in response.text
    
    @allure.title('Проверка удаления курьера без ID')
    def test_delete_courier_none_id_failed(self):
        response = self.courier_manager.api_client.delete_courier(None)
        
        assert response.status_code == 500
        assert "invalid input syntax" in response.text.lower()