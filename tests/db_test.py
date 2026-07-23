import sqlite3

conn = sqlite3.connect("database/spotify.db")

cursor = conn.cursor()

# Show tables
cursor.execute("""
SELECT name 
FROM sqlite_master 
WHERE type='table';
""")

print("Tables:")
print(cursor.fetchall())


# Show columns of your table
cursor.execute("""
PRAGMA table_info(tracks);
""")

print("\nColumns:")
for col in cursor.fetchall():
    print(col)

conn.close()