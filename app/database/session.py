from contextlib import contextmanager
from sqlalchemy.orm import sessionmaker
from app.database.engine import init_db


engine = init_db()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@contextmanager
def get_db():
	"""Yield a database session and ensure it is closed after use.

	Use this in places where dependency injection or context-managed DB access is needed.
	"""
	db = SessionLocal()
	try:
		yield db
	finally:
		db.close()
