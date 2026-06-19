from app.repositories.base import BaseRepository
from app.models import Invoice

class InvoiceRepository(BaseRepository[Invoice]):
    def __init__(self, session):
        super().__init__(Invoice, session)