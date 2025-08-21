
from pydantic import BaseModel,Field,field_validator
import re

class Address(BaseModel):
    street:str
    city:str
    state:str
    zip_code:str
    country:str

    @field_validator('zip_code')
    def validate_zip(cls,v):
        if not re.match(r'^\d{5,6}$',v):
            raise ValueError("Invalid ZIP code format")
        return v