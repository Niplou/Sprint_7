# Сообщения ответов от сервера
class ServerMessages:
    # Сообщения для создания курьера
    CREATION_SUCCESS = '{"ok":true}'
    INSUFFICIENT_DATA_FOR_CREATION = "Недостаточно данных для создания учетной записи"
    LOGIN_ALREADY_EXISTS = "Этот логин уже используется"
    
    # Сообщения для авторизации курьера
    INSUFFICIENT_DATA_FOR_LOGIN = "Недостаточно данных для входа"
    ACCOUNT_NOT_FOUND = "Учетная запись не найдена"
    
    # Сообщения для удаления курьера
    DELETION_SUCCESS = '{"ok":true}'
    COURIER_NOT_FOUND = "Курьера с таким id нет"
    
    # Сообщения для заказов
    ORDER_CREATED_SUCCESS = "Заказ успешно создан"