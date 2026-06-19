from sqlalchemy import Column, Integer, ForeignKey, String, Float, DateTime
from sqlalchemy.orm import relationship
from app.models.base import BaseModel

class Invoice(BaseModel):
    __tablename__ = "invoices"
    order_id = Column(Integer, ForeignKey("orders.id"), unique=True, nullable=False)
    invoice_number = Column(String(50), unique=True, nullable=False)
    pdf_path = Column(String(512))
    issued_at = Column(DateTime)

    order = relationship("Order", back_populates="invoice")