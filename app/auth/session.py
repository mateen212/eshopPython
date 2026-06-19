from typing import Optional

from app.services.auth_service import AuthService


class SessionManager:
    def __init__(self, auth_service: AuthService):
        self.auth_service = auth_service
        self.current_user = None

    def login(self, username_or_email: str, password: str) -> bool:
        user = self.auth_service.authenticate(username_or_email, password)
        if user:
            self.current_user = user
            return True
        return False

    def logout(self):
        self.current_user = None

    def get_current_user(self) -> Optional[object]:
        return self.current_user

    def get_user_role(self) -> Optional[str]:
        """Get the current user's role name."""
        if self.current_user and hasattr(self.current_user, 'role'):
            return self.current_user.role.name if self.current_user.role else None
        return None

    def is_admin(self) -> bool:
        """Check if current user is admin."""
        return self.get_user_role() == "admin"

    def is_customer(self) -> bool:
        """Check if current user is customer."""
        return self.get_user_role() == "customer"

    def is_authenticated(self) -> bool:
        """Check if user is logged in."""
        return self.current_user is not None
