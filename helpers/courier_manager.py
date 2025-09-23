import allure
from helpers.api_client import ApiClient
from helpers.data_generator import CourierDataGenerator


class CourierManager:
    """Менеджер для работы с курьерами"""
    
    def __init__(self):
        self.api_client = ApiClient()
        self.data_generator = CourierDataGenerator()
    
    @allure.step("Создание курьера и получение данных")
    def create_and_get_courier_data(self):
        """Создание курьера и возврат данных"""
        courier_data = self.data_generator.generate_valid_courier_data()
        response = self.api_client.create_courier(courier_data)
        return {
            "response": response,
            "data": courier_data
        }
    
    @allure.step("Авторизация курьера и получение ID")
    def login_and_get_id(self, courier_data):
        """Логин курьера и получение ID"""
        response = self.api_client.login_courier(courier_data)
        response_data = response.json()
        return {
            "id": str(response_data.get("id")),
            "response": response
        }
    
    @allure.step("Полный цикл создания и авторизации курьера")
    def full_courier_lifecycle(self):
        """Полный цикл создания, логина и возврата данных для удаления"""
        creation_result = self.create_and_get_courier_data()
        login_result = self.login_and_get_id(creation_result["data"])
        
        return {
            "creation_response": creation_result["response"],
            "login_response": login_result["response"],
            "courier_data": creation_result["data"],
            "courier_id": login_result["id"]
        }   