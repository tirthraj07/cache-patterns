import mysql.connector
from app.config import get_config

_config = get_config()

conn = mysql.connector.connect(
    host=_config.db_host,
    port=_config.db_port,
    user=_config.db_user,
    password=_config.db_password,
    database=_config.db_name
)

def get_user(user_id):
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM users WHERE id = %s", (user_id,))
    return cur.fetchone()

def save_user(user_id, name, email):
    cur = conn.cursor()
    cur.execute(
        "REPLACE INTO users (id, name, email) VALUES (%s, %s, %s)",
        (user_id, name, email)
    )
    conn.commit()