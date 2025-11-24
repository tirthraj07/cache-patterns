## Overview
This repo contains common cache-to-database coordination strategies—cache-aside, read-through, write-through, write-around, and write-back using Redis and MySQL. Each pattern lives in its own module so you can trace the exact read/write flow from the command line.

## Getting Started
- **Prerequisites:** Python, Docker Desktop (for Redis/MySQL)

- **Start infrastructure:** `docker compose up -d` launches Redis on `6379` and MySQL on `3307`.
- **Bootstrap the database:** `docker exec -i mysql-db mysql -u cache_demo -pcache_demo < schema.sql`.
- **Configure the app:** copy `app_config.toml` if you need different ports or credentials; you can also override entries with `${ENV_VAR}` placeholders plus a `.env`.

## How to Use
- Run all pattern demos: `uv run python -m app.main`. Each pattern writes sample users and prints cache/DB reads.
- Observe write-back persistence: start `uv run python -m app.worker.write_back_worker` in another terminal to drain the Redis queue.


## Detailed Concepts
- **Cache-Aside (`app/patterns/cache_aside.py`):** writes go to MySQL, then the Redis key is invalidated so the next read reloads from the DB.  

![](https://media.geeksforgeeks.org/wp-content/uploads/20240531112059/How-Cache-Aside-Works.webp)

- **Read-Through (`app/patterns/read_through.py`):** documents why Redis lacks true read-through behavior and when managed caches (Hazelcast, DAX, etc.) make sense.  

![](https://codeahoy.com/img/read-through.png)

- **Write-Through (`app/patterns/write_through.py`):** every write persists to MySQL first, then best-effort to Redis with a TTL pulled from config.

![](https://codeopinion.com/wp-content/uploads/2020/11/write-through-1536x893.png)
![](https://codeopinion.com/wp-content/uploads/2020/11/write-through-2-1536x868.png)

- **Write-Around (`app/patterns/write_around.py`):** writes bypass Redis entirely; reads repopulate keys on demand.

![](https://nandan.dev/system-design/images/write-around-cache.png)

- **Write-Back (`app/patterns/write_back.py` + `app/worker/write_back_worker.py`):** writes land in Redis and a queue; a separate worker drains the queue and commits to MySQL asynchronously.

![](https://nandan.dev/system-design/images/write-back-cache.png)