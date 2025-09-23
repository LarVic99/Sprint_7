import requests
import pytest
import allure
from data import ResponseBody, Url, DataForRegistration, DataForOrder, Flags

@pytest.fixture
def create_and_cancel_order():
    created_orders = []

    def _create_order(order_data):
        response = requests.post(f'{Url.MAIN_URL}{Url.CREATE_ORDER}', json=order_data)
        assert response.status_code == 201 and Flags.SUCCESSFUL_ORDER_CREATION in response.json()
        created_orders.append(response.json()['track'])
        return response

    yield _create_order

    # Пост-условие — отмена всех созданных заказов
    for track in created_orders:
        requests.put(f'{Url.MAIN_URL}{Url.ORDER_CANCEL}{track}')

class TestCreationOrder:

    @allure.title('Successful order creation with all color variations. Handle:/api/v1/orders')
    @pytest.mark.parametrize('scooter_color', DataForOrder.scooter_color)
    def test_create_order_with_diff_colors(self, create_and_cancel_order, scooter_color):
        order_data = DataForOrder.order_data.copy()
        order_data['color'] = scooter_color
        create_and_cancel_order(order_data)
