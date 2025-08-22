'''
4. Payment Model :
Fields: id, order_id, amount, method (enum: card, paypal, cod), status (enum: success, failed, pending), 
transaction_id (optional) Custom validator for transaction_id format if method is not COD.

'''

from pydantic import BaseModel, Field,field_validator
from enum import Enum
import re

class Method(str, Enum):
    card = 'card'
    paypal = 'paypal'
    cod = 'cod'

class PaymentStatus(str, Enum):
    success = 'success'
    failed = 'failed'
    pending = 'pending'

class Payment(BaseModel):
    id: int
    order_id: int
    amount: float = Field(gt=0)  # Amount must be greater than 0
    method: Method
    status: PaymentStatus
    transaction_id: str | None = None

    @field_validator('transaction_id', mode='before',always=True)
    def validate_transaction_id(cls, v, values):
        if values.get('method') != Method.cod and not v:
            raise ValueError("Transaction ID is required for non-COD payments")
        if v and not re.match(r'^[A-Z0-9]{10,20}$', v):
            raise ValueError("Invalid transaction ID format")
        return v