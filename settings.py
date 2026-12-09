import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    def __init__(self):
        self.url = os.getenv("URL")
        self.login = os.getenv("LOGIN")
        self.password = os.getenv("PASSWORD")
        self.incorrect_password = os.getenv("INCORRECT_PASSWORD")
        self.locked_user = os.getenv("LOCKED_USER")


settings = Settings()
