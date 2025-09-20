import pytest
import requests
import generators
from data import Url

@pytest.fixture 
def create_courier():
    # Генерация данных
    login = generators.login_generator()
    password = generators.password_generator()
    name = generators.name_generator()

    create_courier_body = {'login': login, 'password': password, 'first_name': name}
    login_courier_body = {'login': login, 'password': password}

    # Создание курьера
    create_resp = requests.post(f'{Url.MAIN_URL}{Url.CREATE_COURIER}', json=create_courier_body)
    assert create_resp.status_code == 201, f"Failed to create courier: {create_resp.text}"

    # Логин курьера (чтобы получить id для удаления)
    login_resp = requests.post(f'{Url.MAIN_URL}{Url.COURIER_LOGIN}', json=login_courier_body)
    assert login_resp.status_code == 200, f"Failed to login courier: {login_resp.text}"

    courier_id = login_resp.json().get("id")
    assert courier_id is not None, "Courier ID not found in login response"

    # Передаём данные в тест
    yield [create_courier_body, login_courier_body, login, password, courier_id]

    # После теста удаляем курьера по id
    delete_resp = requests.delete(f'{Url.MAIN_URL}{Url.COURIER_DELETE}{courier_id}')
    assert delete_resp.status_code in [200, 204], f"Failed to delete courier: {delete_resp.text}"

@pytest.fixture
def generate_courier_data():
    # Генерация данных курьера
    login = generators.login_generator()
    password = generators.password_generator()
    name = generators.name_generator()

    creation_courier_body = {'login': login, 'password': password, 'first_name': name}
    login_courier_body = {'login': login, 'password': password}

    # Создаём курьера (важно, чтобы он существовал)
    create_resp = requests.post(f'{Url.MAIN_URL}{Url.CREATE_COURIER}', json=creation_courier_body)
    assert create_resp.status_code == 201, f"Failed to create courier: {create_resp.text}"

    # Логинимся, чтобы получить id
    login_resp = requests.post(f'{Url.MAIN_URL}{Url.COURIER_LOGIN}', json=login_courier_body)
    assert login_resp.status_code == 200, f"Failed to login courier: {login_resp.text}"

    courier_id = login_resp.json().get("id")
    assert courier_id is not None, "Courier ID not found in login response"

    yield [creation_courier_body, login_courier_body, courier_id]

    # Удаляем курьера
    delete_resp = requests.delete(f'{Url.MAIN_URL}{Url.COURIER_DELETE}{courier_id}')
    assert delete_resp.status_code in [200, 204], f"Failed to delete courier: {delete_resp.text}"
