from typing import List
from datetime import datetime
from app.repositories import NotificationRepository
from app.models import Notification

class NotificationService:
    def __init__(self, notification_repo: NotificationRepository):
        self.notification_repo = notification_repo

    def send(self, user_id: int, title: str, message: str) -> Notification:
        notif = Notification(
            user_id=user_id,
            title=title,
            message=message,
            sent_at=datetime.utcnow()
        )
        return self.notification_repo.add(notif)

    def get_unread(self, user_id: int) -> List[Notification]:
        return self.notification_repo.list(user_id=user_id, is_read=False)

    def mark_read(self, notification_id: int) -> None:
        notif = self.notification_repo.get(notification_id)
        if notif:
            notif.is_read = True
            self.notification_repo.update(notif)
