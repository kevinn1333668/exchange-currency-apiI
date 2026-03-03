from pydantic import BaseModel, Field

class CreateUser(BaseModel):
    username: str = Field(min_length=3, max_length=32)
    password: str = Field(min_length=3, max_length=72)

class ResponseUser(BaseModel):
    id: int
    username: str

class ExchangeCurrency(BaseModel):
    value: float = Field(gt=0)