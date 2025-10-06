import sqlite3
import os

DB_PATH = "data/vulnvoyage.db"
FLAG_PATH = "data/flag.txt"

os.makedirs("data", exist_ok=True)

conn = sqlite3.connect(DB_PATH)
c = conn.cursor()

c.execute('''
CREATE TABLE IF NOT EXISTS users (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          username TEXT UNIQUE,
          password TEXT
);
''')

c.execute('''
CREATE TABLE IF NOT EXISTS comments (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          username TEXT,
          comment TEXT
);
''')

try:
    c.execute("INSERT OR IGNORE INTO users (username, password) VALUES ('alice', 'alice123');")
    c.execute("INSERT OR IGNORE INTO users (username, password) VALUES ('bob', 'bob123');")
    c.execute("INSERT OR IGNORE INTO users (username, password) VALUES ('admin', 'Sup3rS3cret!');")
    conn.commit()
except Exception as e:
    print("Seed error:", e)

c.execute("INSERT INTO comments (username, comment) VALUES (?, ?);", ("alice", "Hello! This is a safe comment, I promise."))
conn.commit()
conn.close()

with open(FLAG_PATH, "w") as f:
    f.write("FLAG{vulnvoyage_intro_success}\n")

print("DB and flag initialized at", DB_PATH, FLAG_PATH)