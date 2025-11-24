from dotenv import load_dotenv
from app.config import load_config
load_dotenv()
config = load_config("app_config.toml")


from app.patterns import (
    cache_aside,
    read_through,
    write_through,
    write_around,
    write_back
)

def divider(title: str):
    print("\n" + "=" * 10 + f" {title} " + "=" * 10)

def main():
    # -------------------------------
    # 1. Cache-Aside
    # -------------------------------
    divider("CACHE ASIDE")

    user_id = 1
    name = "Alice"
    email = "alice@example.com"

    print("Writing (DB + invalidate cache)...")
    cache_aside.set(user_id, name, email)

    print("Reading (should hit DB → cache)...")
    print(cache_aside.get(user_id))

    print("Reading again (should hit cache)...")
    print(cache_aside.get(user_id))

    # -------------------------------
    # 2. Read-Through
    # -------------------------------
    divider("READ THROUGH")

    print("Redis does not support read-through natively.")

    # -------------------------------
    # 3. Write-Through
    # -------------------------------
    divider("WRITE THROUGH")

    user_id = 2
    name = "Bob"
    email = "bob@example.com"

    print("Writing (DB + cache)...")
    write_through.set(user_id, name, email)

    print("Reading (should come from cache)...")
    print(write_through.get(user_id))

    # -------------------------------
    # 4. Write-Around
    # -------------------------------
    divider("WRITE AROUND")

    user_id = 3
    name = "Charlie"
    email = "charlie@example.com"

    print("Writing (DB only, no cache)...")
    write_around.set(user_id, name, email)

    print("Reading (cache miss → DB → cache)...")
    print(write_around.get(user_id))

    # -------------------------------
    # 5. Write-Back
    # -------------------------------
    divider("WRITE BACK")

    user_id = 4
    name = "Dave"
    email = "dave@example.com"

    print("Writing (cache + async queue, DB later)...")
    write_back.set(user_id, name, email)

    print("Reading (should return from cache)...")
    print(write_back.get(user_id))



if __name__ == "__main__":
    main()