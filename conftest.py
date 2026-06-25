import pytest
import requests
from requests_toolbelt.multipart.encoder import MultipartEncoder
from src import data
from src.config import Config
from src import helpers


@pytest.fixture
def registered_user():
    body = {
        "email": f"{helpers.generate_random_string(10)}@ya.ru",
        "password": data.PASSWORD,
        "submitPassword:": data.PASSWORD
    }
    requests.post(Config.SIGNUP_URL, json=body)
    return body

@pytest.fixture
def auth_user_and_return_token(registered_user):
    signin_response = requests.post(Config.SIGNIN_URL, json=registered_user)
    return signin_response.json().get("token", {}).get("access_token")

@pytest.fixture
def create_app_and_return_id(auth_user_and_return_token):
    token = auth_user_and_return_token
    multipart_data = MultipartEncoder(fields=data.APP_INFO)
    headers = {"Authorization": f"Bearer {token}", "Content-Type": multipart_data.content_type}
    create_response = requests.post(Config.CREATE_URL, data=multipart_data, headers=headers)
    return create_response.json().get("id")
