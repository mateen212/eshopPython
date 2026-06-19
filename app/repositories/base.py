from typing import TypeVar, Generic, Type, Optional, List
from sqlalchemy.orm import Session
from app.database.engine import Base

ModelType = TypeVar("ModelType", bound=Base)

class BaseRepository(Generic[ModelType]):
    def __init__(self, model: Type[ModelType], session: Session):
        self.model = model
        self.session = session

    def get(self, id: int) -> Optional[ModelType]:
        return self.session.get(self.model, id)

    def list(self, **filters) -> List[ModelType]:
        query = self.session.query(self.model)
        for key, value in filters.items():
            if value is not None:
                query = query.filter(getattr(self.model, key) == value)
        return query.all()

    def add(self, entity: ModelType) -> ModelType:
        self.session.add(entity)
        self.session.commit()
        return entity

    def update(self, entity: ModelType) -> ModelType:
        self.session.commit()
        return entity

    def delete(self, entity: ModelType) -> None:
        self.session.delete(entity)
        self.session.commit()
