from app.repositories.base import BaseRepository
from app.models import Order, OrderItem

class OrderRepository(BaseRepository[Order]):
    def __init__(self, session):
        super().__init__(Order, session)

class OrderItemRepository(BaseRepository[OrderItem]):
    def __init__(self, session):
        super().__init__(OrderItem, session)