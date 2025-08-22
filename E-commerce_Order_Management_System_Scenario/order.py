'''
3. Order Model :

Fields: id, user (nested), products (list of nested Product), order_date, 
status (enum: pending, shipped, delivered, cancelled), total_amount (computed property)
Validate at least one product in order.


'''

from pydantic import BaseModel, Field, root_validator
from typing import List
from datetime import datetime
from enum import Enum
from product import Product
from user import User


class Status(str, Enum):
    pending = 'pending'
    shipped = 'shipped'
    delivered = 'delivered'
    cancelled = 'cancelled'


class Order(BaseModel):
    id : int
    user : User
    products : List[Product] = Field(..., min_items=1)
    order_date : datetime = Field(default_factory=datetime.now())
    status:Status

test_order = {
    "id": 1,
    "user": {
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
},
    "products": [ {"id":1,
            "name":"Laptop",
            "description":"A high-end gaming laptop", 
            "price":1500.00, 
            "category":"electronics", 
            "tags":["gaming", "laptop"], 
            "stock":10}],
    "order_date":datetime.now(),
    "status": "pending"
}

o = Order(**test_order)
print(o.model_dump())

