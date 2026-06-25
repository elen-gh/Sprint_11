import pytest
import requests
import allure
from requests_toolbelt.multipart.encoder import MultipartEncoder
from src.config import Config
from src import data
from src import helpers


class TestEditApp:

    @allure.title("Успешное редактирование объявления")
    @pytest.mark.parametrize(
        "field_name, new_value",
        [
            ("category", "Книги"),
            ("city", "Санкт-Петербург"),
            ("condition", "Б/у"),
            ("description", "Другое"),
            ("name", "Другое"),
            ("price", "2000")
        ]
    )
    def test_edit_any_fielf_app(self, auth_user_and_return_token, create_app_and_return_id, field_name, new_value):
        token = auth_user_and_return_token
        order_id = create_app_and_return_id
        app_fields = data.APP_INFO.copy()
        app_fields[field_name] = new_value
        multipart_data = MultipartEncoder(fields=app_fields)
        headers = {"Authorization": f"Bearer {token}", "Content-Type": multipart_data.content_type}
        edit_response = requests.patch(f"{Config.EDIT_URL}/{order_id}", data=multipart_data, headers=headers)
        assert edit_response.status_code == 200
        assert "id" in edit_response.json()
        assert "category" in edit_response.json()
        assert "name" in edit_response.json()
        assert "condition" in edit_response.json()
        assert "city" in edit_response.json()
        assert "description" in edit_response.json()
        assert "price" in edit_response.json()

    @allure.title("Редактирование объявления другим пользователем")
    def test_edit_app_invalid_user(self, create_app_and_return_id, auth_user_and_return_token):
        order_id = create_app_and_return_id
        token_2 = helpers.get_token_2()
        app_fields = data.APP_INFO_EDIT
        multipart_data = MultipartEncoder(fields=app_fields)
        headers = {"Authorization": f"Bearer {token_2}","Content-Type": multipart_data.content_type}
        edit_response = requests.patch(f"{Config.EDIT_URL}/{order_id}", data=multipart_data, headers=headers)
        assert edit_response.status_code == 401
        response_json = edit_response.json()
        assert response_json["message"] == data.message_edit_app_invalid_user
        assert response_json["error"] == data.error_edit_app_invalid_user

    