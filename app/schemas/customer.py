from pydantic import BaseModel, EmailStr, Field


class CustomerCreate(BaseModel):
    name: str
    email: EmailStr
    phone: str = Field(min_length=10, max_length=10)
    address: str


class CustomerUpdate(BaseModel):
    name: str
    email: EmailStr
    phone: str = Field(min_length=10, max_length=10)
    address: str


class CustomerResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str
    address: str

    class Config:
        from_attributes = True