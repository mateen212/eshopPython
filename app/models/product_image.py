from sqlalchemy import Column, String, Integer, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from app.models.base import BaseModel

class ProductImage(BaseModel):
    __tablename__ = "product_images"
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    file_path = Column(String(512), nullable=False)
    is_primary = Column(Boolean, default=False)
    sort_order = Column(Integer, default=0)

    product = relationship("Product", back_populates="images")