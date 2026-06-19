from app.repositories.base import BaseRepository
from app.models import BackupHistory

class BackupHistoryRepository(BaseRepository[BackupHistory]):
    def __init__(self, session):
        super().__init__(BackupHistory, session)