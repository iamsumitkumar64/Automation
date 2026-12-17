import time
from faker import Faker
from model.signup_model import SignupModel
from config.faker_config import FakerConfig

class AuthenticateData:
    def __init__(self):
        self.faker: Faker = FakerConfig().getFaker()

    def get_data(self) -> SignupModel:
        username = f"{self.faker.user_name()}_{int(time.time())}"[:30]
        return SignupModel(
            username=username,
            password=self.faker.password(length=10),
        )
