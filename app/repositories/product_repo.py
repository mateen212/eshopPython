from typing import List, Optional
from app.repositories.base import BaseRepository
from app.models import Product

class ProductRepository(BaseRepository[Product]):
    def __init__(self, session):
        super().__init__(Product, session)

    def search(self, query: str) -> List[Product]:
        return self.session.query(Product).filter(Product.name.contains(query)).all()