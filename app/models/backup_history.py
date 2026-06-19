from sqlalchemy import Column, Integer, String, DateTime, Boolean
from app.models.base import BaseModel

class BackupHistory(BaseModel):
    __tablename__ = "backup_history"
    file_path = Column(String(512), nullable=False)
    size_bytes = Column(Integer)
    is_automatic = Column(Boolean, default=False)
    restored_at = Column(DateTime)