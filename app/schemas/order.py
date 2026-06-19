from typing import List, Optional
from pydantic import BaseModel
from .base import BaseSchema
from .cart import CartItemRead

class OrderCreate(BaseSchema):
    customer_id: Optional[int]
    items: List[dict]
    notes: Optional[str] = None

class OrderRead(BaseSchema):
    id: int
    customer_id: Optional[int]
    total: float
    status: str
    items: List[CartItemRead] = []
