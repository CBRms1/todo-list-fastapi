from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker, Session

from app.core.config import settings

engine = create_engine(settings.database_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
    pass

def get_db() -> Session:
    db = SessionLocal()
    try:
        return db
    finally:
        db.close()
        
# alembic migration:
# alembic revision --autogenerate -m "create initial tables"
# alembic upgrade head

# open db terminal with psql:
# psql -h localhost -U username -d database