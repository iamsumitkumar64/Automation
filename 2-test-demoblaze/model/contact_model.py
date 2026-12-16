from pydantic import BaseModel, Field

class ContactModel(BaseModel):
    name: str = Field(min_length=3, max_length=30)
    email: str = Field(min_length=5, max_length=100, pattern=r"^[^@]+@[^@]+\.[^@]+$")
    message: str = Field(min_length=3, max_length=200)