from typing import Optional
from .base import BaseSchema

class CartItemCreate(BaseSchema):
    product_id: int
    quantity: int = 1

class CartItemRead(BaseSchema):
    id: int
    product_id: int
    quantity: int
    subtotal: float
