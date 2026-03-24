import redis
from app.core.config import settings

r = redis.Redis.from_url(settings.REDIS_HOST, decode_responses=True)

def cache_file_metadata(file_id: int, metadata: dict):
    r.hmset(f"file:{file_id}", metadata)

def get_file_metadata(file_id: int):
    return r.hgetall(f"file:{file_id}")
