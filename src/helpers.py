import random
import string
import requests
from src.config import Config
from src import data

def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

def get_token_2():
    body_2 = {
        "email": f"{generate_random_string(10)}@ya.ru",
        "password": data.PASSWORD,
        "submitPassword:": data.PASSWORD
    }
    requests.post(Config.SIGNUP_URL, json=body_2)
    body_2.pop("submitPassword:")
    signin_response = requests.post(Config.SIGNIN_URL, json=body_2)
    token_2 = signin_response.json().get("token", {}).get("access_token")
    return token_2
