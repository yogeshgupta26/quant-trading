import sqlite3

conn = sqlite3.connect(
    "database/trading.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS trades(
id INTEGER PRIMARY KEY,
symbol TEXT,
side TEXT,
price REAL,
qty INTEGER,
created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()