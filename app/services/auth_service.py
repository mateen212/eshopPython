from typing import Optional
import bcrypt
from app.repositories import UserRepository, RoleRepository
from app.models.user import User

class AuthService:
    def __init__(self, user_repo: UserRepository, role_repo: RoleRepository):
        self.user_repo = user_repo
        self.role_repo = role_repo

    def hash_password(self, password: str) -> str:
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    def verify_password(self, plain: str, hashed: str) -> bool:
        return bcrypt.checkpw(plain.encode('utf-8'), hashed.encode('utf-8'))

    def authenticate(self, username_or_email: str, password: str) -> Optional[User]:
        # Try username first, then email
        user = self.user_repo.get_by_username(username_or_email)
        if not user:
            user = self.user_repo.get_by_email(username_or_email)
        if user and self.verify_password(password, user.password_hash):
            return user
        return None

    def register_user(self, username: str, email: str, password: str, full_name: str = "") -> User:
        if self.user_repo.get_by_username(username):
            raise ValueError("Username already exists")
        if self.user_repo.get_by_email(email):
            raise ValueError("Email already exists")
        role = self.role_repo.get_by_name("customer") or self.role_repo.add(Role(name="customer"))
        user = User(
            username=username,
            email=email,
            password_hash=self.hash_password(password),
            full_name=full_name,
            role=role
        )
        return self.user_repo.add(user)