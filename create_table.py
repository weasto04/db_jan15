import sqlite3

conn = sqlite3.connect('fbplayoffs.db')
cursor = conn.cursor()

query = """
    CREATE TABLE IF NOT EXISTS fbplayoffs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    City TEXT,
    Name TEXT
    );
"""

cursor.execute(query)
conn.commit()
conn.close()
