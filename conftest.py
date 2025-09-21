import pytest
import logging
from helpers.courier_manager import CourierManager

logger = logging.getLogger(__name__)


@pytest.fixture
def courier_manager():
    """Фикстура для менеджера курьеров"""
    return CourierManager()


@pytest.fixture
def courier(courier_manager):
    """Фикстура для создания курьера с последующим удалением"""
    courier_info = courier_manager.full_courier_lifecycle()
    yield courier_info
    courier_manager.api_client.delete_courier(courier_info["courier_id"])


@pytest.fixture
def courier_for_deletion(courier_manager):
    """Фикстура для тестов удаления курьера"""
    courier_info = courier_manager.full_courier_lifecycle()
    yield courier_info
    # Удаление выполняется в тесте