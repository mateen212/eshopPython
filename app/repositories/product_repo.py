from typing import List, Optional
from sqlalchemy.orm import joinedload, selectinload
from app.repositories.base import BaseRepository
from app.models import Product

class ProductRepository(BaseRepository[Product]):
    def __init__(self, session):
        super().__init__(Product, session)

    def search(self, query: str) -> List[Product]:
        return (
            self.session.query(Product)
            .options(
                joinedload(Product.category),
                selectinload(Product.images),
                selectinload(Product.inventory)
            )
            .filter(Product.name.contains(query))
            .all()
        )
    
    def list(self, **filters) -> List[Product]:
        """Override list to eagerly load relationships."""
        query = self.session.query(Product)
        
        # Eagerly load relationships
        query = query.options(
            joinedload(Product.category),
            selectinload(Product.images),
            selectinload(Product.inventory)
        )
        
        for key, value in filters.items():
            if value is not None:
                query = query.filter(getattr(Product, key) == value)
        
        return query.all()
    
    def get(self, id: int) -> Optional[Product]:
        """Override get to eagerly load relationships."""
        return (
            self.session.query(Product)
            .options(
                joinedload(Product.category),
                selectinload(Product.images),
                selectinload(Product.inventory)
            )
            .filter(Product.id == id)
            .first()
        )