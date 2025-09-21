from faker import Faker


class CourierDataGenerator:
    """Генератор тестовых данных для курьеров"""
    
    def __init__(self, locale="ru_RU"):
        self.fake = Faker(locale)
    
    def generate_valid_courier_data(self):
        """Генерация валидных данных курьера"""
        return {
            "login": self.fake.user_name(),
            "password": self.fake.password(),
            "firstName": self.fake.first_name()
        }
    
    def generate_invalid_courier_data(self, missing_field):
        """Генерация невалидных данных с отсутствующим полем"""
        data = self.generate_valid_courier_data()
        data[missing_field] = ""
        return data
    
    def generate_courier_without_login(self):
        """Генерация данных без логина"""
        return self.generate_invalid_courier_data("login")
    
    def generate_courier_without_password(self):
        """Генерация данных без пароля"""
        return self.generate_invalid_courier_data("password")


class OrderDataGenerator:
    """Генератор тестовых данных для заказов"""
    
    @staticmethod
    def generate_order_data(color=None):
        """Генерация данных заказа"""
        data = {
            "firstName": "Иван",
            "lastName": "Петров",
            "address": "г.Москва",
            "metroStation": 1,
            "phone": "+7 999 888 7777",
            "rentTime": 4,
            "deliveryDate": "2025-09-20",
            "comment": "Хочу быстрее кататься!",
        }
        
        if color is not None:
            data["color"] = color
            
        return data