from app.repositories.base import BaseRepository
from app.models import Notification

class NotificationRepository(BaseRepository[Notification]):
    def __init__(self, session):
        super().__init__(Notification, session)