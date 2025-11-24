from pydantic import BaseModel


class AppConfig(BaseModel):
    redis_host: str
    redis_port: int
    cache_ttl: int

    db_host: str
    db_port: int
    db_user: str
    db_password: str
    db_name: str
