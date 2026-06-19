from typing import Optional
from app.repositories.base import BaseRepository
from app.models import Inventory, InventoryHistory

class InventoryRepository(BaseRepository[Inventory]):
    def __init__(self, session):
        super().__init__(Inventory, session)

    def get_by_product(self, product_id: int) -> Optional[Inventory]:
        return self.session.query(Inventory).filter_by(product_id=product_id).first()

class InventoryHistoryRepository(BaseRepository[InventoryHistory]):
    def __init__(self, session):
        super().__init__(InventoryHistory, session)