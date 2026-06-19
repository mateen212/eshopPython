from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from app.settings import settings

Base = declarative_base()

def init_db():
    engine = create_engine(settings.database_url, echo=settings.debug)
    Base.metadata.create_all(bind=engine)
    return engine
