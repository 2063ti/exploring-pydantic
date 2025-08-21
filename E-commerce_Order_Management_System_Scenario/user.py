'''
Project: E-commerce Order Management System Scenario 

You are building the backend for an e-commerce platform. 
You need to design Pydantic models for users, products, orders, payments, and shipping.
The models should include validation, nested relationships, enums, custom validators, field aliases, default values, and error handling.


Requirements & Tasks

1. User Model :

Fields: id, name, email, phone, address (nested), 
role (enum: customer, admin, seller) Validate email format and phone number.

Optional fields: profile_picture_url, date_joined (default: now).

'''
from pydantic import BaseModel,EmailStr,Field,field_validator
from enum import Enum
from datetime import datetime
from address import Address
from typing import Optional
import re

class Role(str,Enum):
    customer = 'customer'
    admin='admin'
    seller='seller'


class User(BaseModel):
    id:int
    name:str = Field(
        ...,
        min_length=3,
        max_length=50,
        description="Employee Name",
        examples="stiffen smith"
    )
    email:EmailStr
    phone:str
    # phone: str = Field(..., regex=r"^\+?\d{10,15}$", description="Phone number with optional + and 10-15 digits")
    address:Address
    role:Role
    # profile_picture_url:str | None = None
    profile_picture_url:Optional[str] = None
    joined_date:datetime = Field(default_factory=datetime.now)

    @field_validator('phone')
    def validate_phone(cls,v):
        if not re.match(r'^\+?\d{10,15}$', v):
            raise ValueError('Invalid phone number format')
        

test_user = {
    "id": 1,
    "name": "Stiffen Smith",
    "email": "stiffen@example.com",
    "phone": "+919876543210",
    "address": {
        "street": "221B Baker Street",
        "city": "London",
        "state": "UK",
        "zip_code": "123456",
        "country":"UK"
    },
    "role": "customer",
    "profile_picture_url": "https://example.com/profile.jpg"
}

user = User(**test_user)
print(user.model_dump())