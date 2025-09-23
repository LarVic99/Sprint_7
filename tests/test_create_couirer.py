import requests
import pytest
import allure
from data import ResponseBody, Url, DataForRegistration

@allure.feature("Создание курьера")
class TestsCreateNewCourier:

    @allure.title('Успешное создание нового курьера')
    def test_creation_courier_success(self, generate_courier_data):
        with allure.step("Отправка запроса на создание нового курьера"):
            registration = requests.post(
                f'{Url.MAIN_URL}{Url.CREATE_COURIER}',
                json=generate_courier_data[0]
            )

        with allure.step("Проверка кода ответа и тела ответа"):
            assert registration.status_code == 201
            assert registration.json() == ResponseBody.COURIER_CREATION_SUCCESS

    @allure.title('Ошибка при регистрации двух одинаковых курьеров')
    def test_creation_courier_clone_error(self, create_courier):
        with allure.step("Повторная отправка запроса с теми же данными"):
            response = requests.post(
                f'{Url.MAIN_URL}{Url.CREATE_COURIER}',
                json=create_courier[0]
            )

        with allure.step("Проверка кода ответа и сообщения об ошибке"):
            assert response.status_code == 409
            assert response.json() == ResponseBody.COURIER_NAME_ALREADY_EXIST

    @allure.title('Ошибка при нехватке обязательных данных (Login/Password)')
    @pytest.mark.parametrize('data_setup', DataForRegistration.reg_data)
    def test_creation_courier_deficit_data_error(self, data_setup):
        with allure.step("Отправка запроса с неполными данными"):
            response = requests.post(
                f'{Url.MAIN_URL}{Url.CREATE_COURIER}',
                json=data_setup
            )

        with allure.step("Проверка кода ответа и тела ошибки"):
            assert response.status_code == 400
            assert response.json() == ResponseBody.COURIER_REGISTRATION_NOT_ENOUGH_DATA
