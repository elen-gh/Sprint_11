import requests
import allure
from src.config import Config
from src import data
from src import helpers


class TestSignupUser:
        
    @allure.title("Успешная регистрация пользователя с уникальным email")
    def test_signup_new_user(self):
        body = {
            "email": f"{helpers.generate_random_string(10)}@ya.ru",
            "password":  data.PASSWORD,
            "submitPassword:": data.PASSWORD
            }
        signup_response = requests.post (Config.SIGNUP_URL, json=body)
        assert signup_response.status_code == 201
        response_json = signup_response.json()
        assert "access_token" in response_json["access_token"]
        assert "id" in response_json["user"]
        assert "name" in response_json["user"]
        assert "email" in response_json["user"]

    @allure.title("Невозможна регистрация пользователя c используемым email")
    def test_signup_user_double(self, registered_user):
        body = registered_user
        signup_response = requests.post (Config.SIGNUP_URL, json=body)
        assert signup_response.status_code == 400
        response_json = signup_response.json()
        assert response_json["message"] == data.message_signup_user_double