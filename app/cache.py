import redis
import os
from dotenv import load_dotenv

load_dotenv()

r = redis.Redis(host=os.getenv("REDIS_HOST"), port=int(os.getenv("REDIS_PORT")), decode_responses=True)

def get_cache(key):
    return r.get(key)

def set_cache(key, value, timeout=None):
    timeout = timeout or int(os.getenv("CACHE_TIMEOUT", 30))
    r.setex(key, timeout, value)
