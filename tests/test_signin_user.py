import requests
import allure
from src.config import Config


class TestSigninUser:

    @allure.title("Логин пользователя валидные данные")
    def test_signin_user_valid_data(self, registered_user):
        body = registered_user
        signin_response = requests.post (Config.SIGNIN_URL, json=body)
        assert signin_response.status_code == 201
        response_json = signin_response.json()
        assert "access_token" in response_json["token"]
        assert "id" in response_json["user"]
        assert "name" in response_json["user"]
        assert "email" in response_json["user"]
        assert "avatar" in response_json["user"]
        assert "admin" in response_json["user"]
