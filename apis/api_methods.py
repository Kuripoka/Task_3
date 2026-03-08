import requests
import allure
from urls import urls
from helpers import generate_user_data


class AuthMethods:

    @allure.step("Регистрация пользователя")
    def register_user(self, user_data=None):
        if user_data is None:
            user_data = generate_user_data()
        response = requests.post(
            f'{urls.API_BASE_URL}{urls.AUTH_REGISTER}',
            json=user_data
        )
        return response

    @allure.step("Удаление пользователя")
    def delete_user(self, access_token):
        headers = {
            'Authorization': access_token
        }
        response = requests.delete(
            f'{urls.API_BASE_URL}{urls.AUTH_USER}',
            headers=headers
        )
        return response
