from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncEngine
from sqlalchemy.ext.declarative import declarative_base

from config import settings

DB_URL = settings.DATABASE_URL

async_engine = AsyncEngine(DB_URl,echo=True,)

AsyncSession = async_sessionmaker(bind=async_engine, autoFlush=False, autoCommit = False)

Base = declarative_base()

