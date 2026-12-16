from pydantic import BaseModel, Field

class PurchaseModel(BaseModel):
    name: str = Field(min_length=3, max_length=30)
    country: str = Field(min_length=3, max_length=30)
    city: str = Field(min_length=3, max_length=30)
    credit_card: str = Field(min_length=13, max_length=19)
    month: str = Field(min_length=1, max_length=2)
    year: str = Field(min_length=2, max_length=4)