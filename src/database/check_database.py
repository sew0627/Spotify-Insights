from src.database.database import Database

db = Database()

tables = db.fetchall("""
SELECT name
FROM sqlite_master
WHERE type='table';
""")

print("\nTables in database:\n")

for table in tables:
    print(table[0])

db.close()