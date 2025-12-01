from sqlalchemy import Column, Integer, String, Float, DateTime, create_engine
from datetime import datetime
from .database import Base, SQLALCHEMY_DATABASE_URL
from .config import PG_DSN
#from sqlalchemy.ext.asyncio import create_async_engine

engine = create_engine(SQLALCHEMY_DATABASE_URL)
#engine = create_async_engine(PG_DSN)

class Advertisement(Base):
    __tablename__ = "advertisements"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), index=True)
    description = Column(String(500))
    price = Column(Float)
    author = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)