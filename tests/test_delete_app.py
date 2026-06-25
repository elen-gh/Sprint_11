import requests
import allure
from src.config import Config


class TestDeleteApp:

    @allure.title("Удаление объявления")
    def test_delete_app(self, auth_user_and_return_token, create_app_and_return_id):
        token = auth_user_and_return_token
        order_id = create_app_and_return_id
        delete_response = requests.delete(f"{Config.DELETE_URL}/{order_id}", 
            headers={"Authorization": f"Bearer {token}"})
        assert delete_response.status_code == 200