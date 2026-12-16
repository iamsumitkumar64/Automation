from faker import Faker
from model.purchase_model import PurchaseModel
from config.faker_config import FakerConfig

class PurchaseData:
    def __init__(self):
        self.faker: Faker = FakerConfig().getFaker()

    def get_data(self) -> PurchaseModel:
        return PurchaseModel(
            name=self.faker.name()[:30],
            country=self.faker.country()[:30],
            city=self.faker.city()[:30],
            credit_card=self.faker.credit_card_number(card_type="visa"),
            month=str(self.faker.random_int(min=1, max=12)),
            year=str(self.faker.random_int(min=2026, max=2030)),
        )
