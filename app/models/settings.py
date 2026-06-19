from sqlalchemy import Column, String, Text
from app.models.base import BaseModel

class Settings(BaseModel):
    __tablename__ = "app_settings"
    key = Column(String(100), unique=True, nullable=False)
    value = Column(Text)