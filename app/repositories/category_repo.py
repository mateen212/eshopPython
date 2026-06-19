from app.repositories.base import BaseRepository
from app.models import Category

class CategoryRepository(BaseRepository[Category]):
    def __init__(self, session):
        super().__init__(Category, session)

    def get_by_name(self, name: str):
        return self.session.query(Category).filter_by(name=name).first()