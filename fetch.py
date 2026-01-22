import sqlite3
import pandas as pd

conn = sqlite3.connect('fbplayoffs.db')
cursor = conn.cursor()
query = """
    SELECT * 
    FROM fbplayoffs;
"""

cursor.execute(query)
records = cursor.fetchall()
conn.close()

teamCounts = []

for record in records:
    teamCounts.append((len(record[1]), len(record[2])))
print(teamCounts)