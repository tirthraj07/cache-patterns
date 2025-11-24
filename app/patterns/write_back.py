"""
Write-back Pattern
Write-back cache is a caching strategy where data is initially written only to a high-speed cache, and the update to the main storage (like main memory or disk) is done asynchronously.


When a write operation occurs, the data is written immediately to the cache, and the processor or application can continue with other tasks without waiting for the slower main storage to update. The write operation is considered complete as soon as the data is in the cache.

Advantages:
- Faster writes
- Lower latency
- High throughput

Disadvantages:
- Data loss if cache is lost
- Inconsistency between cache and main storage: Eventual DB consistency


That's why it's mostly used for:
- Analytics
- Logs
- Counters
- Metrics
- High throughput systems
"""

import json

from app.cache import redis_client
from app.db import save_user, get_user
from app.config import get_config

_config = get_config()

QUEUE = "write_back_queue"

def set(user_id, name, email):
    key = f"user:{user_id}"

    # Store in cache
    redis_client.set(key, json.dumps({
        "id": user_id,
        "name": name,
        "email": email
    }))

    # Push write job to queue
    redis_client.rpush(QUEUE, json.dumps({
        "id": user_id,
        "name": name,
        "email": email
    }))

# Run a seperate process to handle the write jobs: /app/workers/write_back_worker.py

def get(user_id):
    key = f"user:{user_id}"

    cached = redis_client.get(key)
    if cached:
        return json.loads(cached)

    # Fallback if not in cache
    user = get_user(user_id)

    if user:
        redis_client.set(key, json.dumps(user))

    return user