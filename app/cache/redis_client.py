import redis
from app.config import get_config

_config = get_config()

redis_client = redis.Redis(
    host=_config.redis_host,
    port=_config.redis_port,
    decode_responses=True    
)