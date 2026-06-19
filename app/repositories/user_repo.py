from typing import Optional
from app.repositories.base import BaseRepository
from app.models import User, Role

class UserRepository(BaseRepository[User]):
    def __init__(self, session):
        super().__init__(User, session)

    def get_by_username(self, username: str) -> Optional[User]:
        return self.session.query(User).filter_by(username=username).first()

    def get_by_email(self, email: str) -> Optional[User]:
        return self.session.query(User).filter_by(email=email).first()

class RoleRepository(BaseRepository[Role]):
    def __init__(self, session):
        super().__init__(Role, session)

    def get_by_name(self, name: str) -> Optional[Role]:
        return self.session.query(Role).filter_by(name=name).first()