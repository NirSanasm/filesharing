from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncEngine
from sqlalchemy.ext.declarative import declarative_base
import redis
from .config import settings
from sqlalchemy.ext.asyncio import create_async_engine

DB_URL = settings.DATABASE_URL

async_engine = create_async_engine(DB_URL, echo=True)

AsyncSession = async_sessionmaker(bind=async_engine, autoFlush=False, autoCommit = False)

Base = declarative_base()



r = redis.Redis(
    port=settings.REDIS_PORT, 
    host=settings.REDIS_HOST,
    decode_responses='False',
    username=settings.REDIS_USERNAME,
    password=settings.REDIS_PASSWORD,
)

