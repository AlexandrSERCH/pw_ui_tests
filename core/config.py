import os

ENV = os.getenv("ENV", "prod").lower()

URLS = {
    "prod": {
        "register": "https://qa-mesto.praktikum-services.ru/signup",
        "login": "https://qa-mesto.praktikum-services.ru/signin",
        "main": "https://qa-mesto.praktikum-services.ru/",
    },
    "dev": {
        "site": "",
        "order": "",
    },
}

def register_url():
    return URLS[ENV]["register"]

def login_url():
    return URLS[ENV]["login"]

def main_url():
    return URLS[ENV]["main"]
