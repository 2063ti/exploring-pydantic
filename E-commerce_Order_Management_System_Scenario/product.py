'''
2. Product Model :

Fields: id, name, description, price, category (enum), tags (list of strings), stock, is_active (default: True) 
Validate price is positive, name length, and stock is non-negative.


'''
from pydantic import BaseModel, Field, validator
from typing import List, Optional
from enum import Enum

class Category(str, Enum):
    electronics = 'electronics'
    fashion = 'fashion'
    books = 'books'
    home = 'home'

class Product(BaseModel):
    id:int
    name:str = Field(..., min_length=1, max_length=100)
    description:Optional[str]=None
    price:float = Field(..., gt=0, description="Price must be positive")
    category:Category
    tags:List[str]=[]
    stock:int = Field(...,ge=0,description="Stock must be non-negative")
    is_active:bool=True

test_product={"id":1,
            "name":"Laptop",
            "description":"A high-end gaming laptop", 
            "price":1500.00, 
            "category":"electronics", 
            "tags":["gaming", "laptop"], 
            "stock":10}

p1 = Product(**test_product)

print(p1.model_dump())