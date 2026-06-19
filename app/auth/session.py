from app.repositories import UserRepository

class SessionManager:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo
        self.current_user = None

    def login(self, username: str, password: str) -> bool:
        # Authenticate logic
        pass

    def logout(self):
        self.current_user = None

    def get_current_user(self):
        return self.current_user
