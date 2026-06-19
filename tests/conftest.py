import pytest
from app.database.engine import init_db
from app.database.session import SessionLocal

@pytest.fixture(scope="session")
def db():
    init_db()
    session = SessionLocal()
    yield session
    session.close()
