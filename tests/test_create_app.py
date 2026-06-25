import pytest
import requests
import allure
from requests_toolbelt.multipart.encoder import MultipartEncoder
from src.config import Config
from src import data


class TestCreateApp:

    @allure.title("Успешное создание объявления")
    @pytest.mark.parametrize(
        "category",
        [
            "Авто",
            "Книги",
            "Садоводство",
            "Хобби",
            "Технологии"
        ]
    )
    def test_create_app(self, auth_user_and_return_token, category):
        token = auth_user_and_return_token
        app_fields = data.APP_INFO.copy()
        app_fields["category"] = category
        multipart_data = MultipartEncoder(fields=app_fields)
        headers = {"Authorization": f"Bearer {token}","Content-Type": multipart_data.content_type}
        create_response = requests.post(Config.CREATE_URL, data=multipart_data, headers=headers)
        assert create_response.status_code == 201
        response_json = create_response.json()
        assert "id" in response_json
        assert "category" in response_json
        assert "name" in response_json
        assert "condition" in response_json
        assert "city" in response_json
        assert "description" in response_json
        assert "price" in response_json