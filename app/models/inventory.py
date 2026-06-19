from sqlalchemy import Column, Integer, ForeignKey, String
from sqlalchemy.orm import relationship
from app.models.base import BaseModel

class Inventory(BaseModel):
    __tablename__ = "inventories"
    product_id = Column(Integer, ForeignKey("products.id"), unique=True, nullable=False)
    quantity = Column(Integer, default=0, nullable=False)
    low_stock_threshold = Column(Integer, default=5)

    product = relationship("Product", back_populates="inventory")

class InventoryHistory(BaseModel):
    __tablename__ = "inventory_history"
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    previous_quantity = Column(Integer)
    new_quantity = Column(Integer)
    change_reason = Column(String(255))
    changed_by_user_id = Column(Integer, ForeignKey("users.id"))

    product = relationship("Product")
    changed_by = relationship("User")