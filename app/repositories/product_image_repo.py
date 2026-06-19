from app.repositories.base import BaseRepository
from app.models import ProductImage

class ProductImageRepository(BaseRepository[ProductImage]):
    def __init__(self, session):
        super().__init__(ProductImage, session)