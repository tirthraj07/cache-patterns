"""
Write Around Pattern

In this pattern, we first check the cache for the data. 
If the data is not found, we fetch it from the database and store it in the cache.
If the data is found in the cache, we return it immediately.

We do not insert value in cache during write operations.
Writes bypass cache entirely.

| Pattern      | Write behavior              | Read behavior           |
| ------------ | --------------------------- | ----------------------- |
| Cache-Aside  | Write DB + invalidate cache | Read Cache → DB → Cache |
| Write-Around | Write only DB               | Read Cache → DB → Cache |
"""

import json

from app.cache import redis_client
from app.db import save_user, get_user
from app.config import get_config

_config = get_config()

def set(user_id, name, email):
    # Write directly to DB
    save_user(user_id, name, email)
    # DO NOT update cache


def get(user_id):
    key = f"user:{user_id}"

    # Step 1: Try cache
    cached = redis_client.get(key)
    if cached:
        return json.loads(cached)

    # Step 2: Cache miss → read from DB
    user = get_user(user_id)
    if not user:
        return None

    # Step 3: Store in cache
    redis_client.setex(key, _config.cache_ttl, json.dumps(user))

    return user
