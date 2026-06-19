from typing import Optional
from app.repositories.base import BaseRepository
from app.models import Cart, CartItem

class CartRepository(BaseRepository[Cart]):
    def __init__(self, session):
        super().__init__(Cart, session)

    def get_by_user(self, user_id: int) -> Optional[Cart]:
        return self.session.query(Cart).filter_by(user_id=user_id).first()

class CartItemRepository(BaseRepository[CartItem]):
    def __init__(self, session):
        super().__init__(CartItem, session)