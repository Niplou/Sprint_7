import requests
import allure
from config import BASE_URL, COURIER, COURIER_LOGIN, COURIER_DELETE, ORDERS, ORDERS_LIST


class ApiClient:
    """Клиент для работы с API сервиса Scooter"""
    
    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url
    
    def _make_request(self, method, endpoint, **kwargs):
        """Базовый метод для выполнения HTTP запросов"""
        url = f"{self.base_url}{endpoint}"
        response = method(url, **kwargs)
        return response
    
    @allure.step("Создание курьера")
    def create_courier(self, data):
        """Создание курьера"""
        return self._make_request(requests.post, COURIER, data=data)
    
    @allure.step("Авторизация курьера")
    def login_courier(self, data):
        """Логин курьера"""
        return self._make_request(requests.post, COURIER_LOGIN, data=data)
    
    @allure.step("Удаление курьера с ID: {courier_id}")
    def delete_courier(self, courier_id):
        """Удаление курьера"""
        return self._make_request(requests.delete, f"{COURIER_DELETE}{courier_id}")
    
    @allure.step("Создание заказа")
    def create_order(self, data, headers=None):
        """Создание заказа"""
        if headers is None:
            headers = {"Content-type": "application/json"}
        return self._make_request(requests.post, ORDERS, headers=headers, json=data)
    
    @allure.step("Получение списка заказов")
    def get_orders_list(self):
        """Получение списка заказов"""
        return self._make_request(requests.get, ORDERS_LIST)