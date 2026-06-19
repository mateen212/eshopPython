from typing import Optional, List
from .base import BaseSchema

class InvoiceRead(BaseSchema):
    id: int
    order_id: int
    file_path: str
    created_at: str
    qr_code: Optional[str] = None
