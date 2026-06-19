from typing import Optional
from .base import BaseSchema

class CategoryRead(BaseSchema):
    id: int
    name: str
    description: Optional[str] = None
    product_count: Optional[int] = 0
