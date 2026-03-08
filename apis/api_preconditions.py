import pytest
from apis.api_methods import AuthMethods
from helpers import generate_user_data


@pytest.fixture(scope='class')
def register_and_delete_user():
    user_data = generate_user_data()
    auth_methods = AuthMethods()

    register_response = auth_methods.register_user(user_data)

    access_token = register_response.json().get('accessToken') if register_response.status_code == 200 else None
    refresh_token = register_response.json().get('refreshToken') if register_response.status_code == 200 else None
    
    auth_data = {
        'email': user_data.get('email'),
        'password': user_data.get('password'),
        'name': user_data.get('name'),
        'accessToken': access_token,
        'refreshToken': refresh_token
    }
    
    yield auth_data

    if access_token:
        auth_methods.delete_user(access_token)
