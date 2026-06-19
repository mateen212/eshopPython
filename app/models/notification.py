from sqlalchemy import Column, Integer, ForeignKey, String, Boolean, DateTime, Text
from sqlalchemy.orm import relationship
from app.models.base import BaseModel

class Notification(BaseModel):
    __tablename__ = "notifications"
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String(255), nullable=False)
    message = Column(Text)
    is_read = Column(Boolean, default=False)
    sent_at = Column(DateTime)

    user = relationship("User", back_populates="notifications")