from app.cache.redis_client import redis_client
from app.db.mysql_client import save_user
import json
import time

QUEUE = "write_back_queue"

def run():
    print("Write-back worker running...")

    while True:
        _, msg = redis_client.brpop(QUEUE)
        job = json.loads(msg)

        try:
            save_user(
                job["id"],
                job["name"],
                job["email"]
            )
        except Exception as e:
            # Retry on failure
            redis_client.rpush(QUEUE, msg)
            time.sleep(1)

if __name__ == "__main__":
    run()
