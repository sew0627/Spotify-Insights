import sqlite3

from src.utils.config import DATABASE_PATH

connection = sqlite3.connect(DATABASE_PATH)

cursor = connection.cursor()

# Count records
cursor.execute("SELECT COUNT(*) FROM tracks")
print("Total Records:", cursor.fetchone()[0])

# Show columns
cursor.execute("PRAGMA table_info(tracks)")
print("\nColumns:")
for column in cursor.fetchall():
    print(column)

connection.close()