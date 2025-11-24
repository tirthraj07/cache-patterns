"""
Cache Aside Pattern

In this pattern, we first check the cache for the data. 
If the data is not found, we fetch it from the database and store it in the cache.
If the data is found in the cache, we return it immediately.

We do not insert value in cache during write operations.
"""

import json

from app.cache import redis_client
from app.db import get_user, save_user
from app.config import get_config

_config = get_config()

def set(user_id, name, email):
    # Only write to DB
    try:
        save_user(user_id, name, email)     # Critical
    except Exception:
        raise Exception("DB write failed")

    try:
        # Invalidate cache
        redis_client.delete(f"user:{user_id}")  # Non-critical
    except Exception:
        pass  # Redis failure must NOT break the request

def get(user_id):
    key = f"user:{user_id}"

    cached = redis_client.get(key)
    if cached:
        return json.loads(cached)
    
    user = get_user(user_id)
    if user:
        redis_client.set(key, json.dumps(user), ex=_config.cache_ttl)
        return user
    
    return None