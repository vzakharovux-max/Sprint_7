import random
import string
import requests

from urls import Urls

def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))

def generate_courier_data():
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10)
    }

def delete_courier_by_credentials(login, password):
    login_response = requests.post(
        Urls.LOGIN_URL,
        json={"login": login, "password": password}
    )
    if login_response.status_code == 200:
        courier_id = login_response.json().get("id")
        if courier_id:
            requests.delete(f"{Urls.COURIER_URL}/{courier_id}")
