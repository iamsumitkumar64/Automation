from faker import Faker
from model.contact_model import ContactModel
from config.faker_config import FakerConfig

class ContactData:
    def __init__(self):
        self.faker: Faker = FakerConfig().getFaker()

    def get_data(self) -> ContactModel:
        return ContactModel(
            name=self.faker.name()[:30],
            email=self.faker.email(),
            message=self.faker.sentence(nb_words=6)[:200],
        )
