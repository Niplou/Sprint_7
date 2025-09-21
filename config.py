# Базовые настройки API
BASE_URL = "https://qa-scooter.praktikum-services.ru"
API_VERSION = "/api/v1"

# Базовые пути
COURIER_BASE = f"{API_VERSION}/courier"
ORDERS_BASE = f"{API_VERSION}/orders"

# API endpoints
COURIER = COURIER_BASE
COURIER_LOGIN = f"{COURIER_BASE}/login"
COURIER_DELETE = f"{COURIER_BASE}/"
COURIER_ORDERS_COUNT = f"{COURIER_BASE}/:id/ordersCount"

ORDERS = ORDERS_BASE
ORDERS_LIST = ORDERS_BASE
ORDERS_FINISH = f"{ORDERS_BASE}/finish/"
ORDERS_CANCEL = f"{ORDERS_BASE}/cancel"
ORDERS_TRACK = f"{ORDERS_BASE}/track"
ORDERS_ACCEPT = f"{ORDERS_BASE}/accept/:id"