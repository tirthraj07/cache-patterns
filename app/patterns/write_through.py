"""
Write Through Pattern

In this pattern, data is written to both, the cache and the database synchronously.
This ensures that the data is always available in both the cache and the database.

Advantages:
Fast reads
Strong consistency
Fault tolerance

Disadvantages:
Slow writes

Redis is only a performance optimization, not a source of truth.
That means:
    If Redis fails → correctness is still maintained via the DB
    Temporary inconsistency is acceptable

Two-phase commit is only worth it when:
    Both systems are critical sources of truth
    You cannot tolerate inconsistency

What real systems do instead: DB-first, cache best-effor
"""

import json

from app.cache import redis_client
from app.db import save_user, get_user
from app.config import get_config

_config = get_config()

def set(user_id, name, email):
    # Step 1: DB is mandatory
    try:
        save_user(user_id, name, email)
    except Exception:
        raise Exception("DB write failed")

    # Step 2: Cache is best-effort
    try:
        redis_client.setex(
            f"user:{user_id}",
            _config.cache_ttl,
            json.dumps({"id": user_id, "name": name, "email": email})
        )
    except Exception:
        pass


def get(user_id):
    key = f"user:{user_id}"

    data = redis_client.get(key)
    if data:
        return json.loads(data)

    # Cache MISS —> go to DB
    user = get_user(user_id)
    if not user:
        return None

    # Rehydrate cache with TTL
    redis_client.setex(key, _config.cache_ttl, json.dumps(user))

    return user