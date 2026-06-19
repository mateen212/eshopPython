from sqlalchemy.orm import sessionmaker
from app.database.engine import init_db

engine = init_db()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
