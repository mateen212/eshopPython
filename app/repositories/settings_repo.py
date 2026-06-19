from app.repositories.base import BaseRepository
from app.models.settings import Settings as SettingsModel

class SettingsRepository(BaseRepository[SettingsModel]):
    def __init__(self, session):
        super().__init__(SettingsModel, session)