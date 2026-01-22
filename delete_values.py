import sqlite3

conn = sqlite3.connect('fbplayoffs.db')
cursor = conn.cursor()

query = """
    DELETE FROM fbplayoffs
    WHERE Name IN ('Bills', 'Texans', '49ers', 'Bears');
"""

cursor.execute(query)
conn.commit()
conn.close()
