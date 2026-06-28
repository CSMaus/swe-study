import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.core.config import settings


class Base(DeclarativeBase):
    pass


def db_url() -> str:
    pwd = os.getenv("POSTGRES_PASSWORD", "")
    db = settings.db
    return f"postgresql+psycopg://{db.user}:{pwd}@{db.host}:{db.port}/{db.name}"


engine = create_engine(db_url(), future=True)
Session = sessionmaker(bind=engine, expire_on_commit=False)
