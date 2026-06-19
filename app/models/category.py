from sqlalchemy import Column, String, Integer, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.models.base import BaseModel

class Category(BaseModel):
    __tablename__ = "categories"
    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text)
    parent_id = Column(Integer, ForeignKey("categories.id"))

    # Use lambda to defer column resolution until after class definition
    parent = relationship("Category", remote_side=lambda: Category.id, backref="subcategories")
    products = relationship("Product", back_populates="category")
