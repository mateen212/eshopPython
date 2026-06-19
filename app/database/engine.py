from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.engine import URL
from app.settings import settings


Base = declarative_base()


def create_engine_from_url(db_url: str):
    """Create a SQLAlchemy engine with sensible defaults for SQLite and Postgres."""
    # support sqlite memory/file and postgres URLs
    connect_args = {}
    if db_url.startswith("sqlite:"):
        # allow multithreaded access in desktop app
        connect_args = {"check_same_thread": False}

    engine = create_engine(db_url, echo=settings.debug, connect_args=connect_args)
    return engine


def init_db():
    """Initialize DB engine and create tables if needed (convenience for local dev).

    For production use Alembic migrations.
    """
    engine = create_engine_from_url(settings.database_url)
    # create tables for quick start; migrations should be used for upgrades
    Base.metadata.create_all(bind=engine)
    # Ensure compatibility with older DBs: add recently added columns if missing
    try:
        from sqlalchemy import inspect
        inspector = inspect(engine)
        if 'users' in inspector.get_table_names():
            cols = [c['name'] for c in inspector.get_columns('users')]
            with engine.connect() as conn:
                if 'phone' not in cols:
                    try:
                        conn.exec_driver_sql("ALTER TABLE users ADD COLUMN phone VARCHAR(50)")
                        conn.commit()
                    except Exception:
                        pass
                if 'avatar' not in cols:
                    try:
                        conn.exec_driver_sql("ALTER TABLE users ADD COLUMN avatar VARCHAR(255)")
                        conn.commit()
                    except Exception:
                        pass
        
        # Add cost_price column to products table if missing
        if 'products' in inspector.get_table_names():
            cols = [c['name'] for c in inspector.get_columns('products')]
            with engine.connect() as conn:
                if 'cost_price' not in cols:
                    try:
                        conn.exec_driver_sql("ALTER TABLE products ADD COLUMN cost_price FLOAT DEFAULT 0.0")
                        conn.commit()
                    except Exception:
                        pass
    except Exception:
        # If inspection or ALTER fails, skip - migrations should handle it in production
        pass
    return engine
