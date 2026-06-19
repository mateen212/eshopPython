from typing import Optional, List
from pydantic import BaseModel
from .base import BaseSchema

class ProductCreate(BaseSchema):
    name: str
    description: Optional[str] = None
    price: float
    cost_price: Optional[float] = None
    category_id: Optional[int] = None
    sku: Optional[str] = None
    barcode: Optional[str] = None
    stock_quantity: int = 0

class ProductRead(BaseSchema):
    id: int
    name: str
    description: Optional[str]
    price: float
    sku: Optional[str]
    category_id: Optional[int]
    stock_quantity: int
    images: Optional[List[str]] = []
