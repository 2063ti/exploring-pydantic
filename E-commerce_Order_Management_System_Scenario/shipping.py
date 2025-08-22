'''
5. Shipping Model :

Fields: id, order_id, address (nested), shipped_date, delivery_date, tracking_number (optional) 

Validate dates: delivery_date >= shipped_date. Address Model Fields: street, city, state, zip_code, country
Validate zip_code format.
'''

from pydantic   import BaseModel,Field
from enum import Enum
from address import Address
from datetime import datetime

class Method(str, Enum):
    STANDARD = "standard"
    EXPRESS = "express"
    OVERNIGHT = "overnight"

class Shipping(BaseModel):
    id:int
    order_id:int
    address:Address
    shipped_date:datetime
    delivery_date:datetime
    tracking_number:str = Field(default=None, regex=r'^[A-Z0-9]{10,20}$')  # Optional tracking number with regex validation
    method:Method

