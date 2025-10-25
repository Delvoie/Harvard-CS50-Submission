import sqlite3

# Connect to the database
conn = sqlite3.connect('fiftyville.db')
cursor = conn.cursor()

# Get all table names
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()
print("Tables in the database:")
for table in tables:
    print(f"  - {table[0]}")

print("\n" + "="*80 + "\n")

# Get schema for each table
for table in tables:
    table_name = table[0]
    cursor.execute(f"SELECT sql FROM sqlite_master WHERE type='table' AND name='{table_name}';")
    schema = cursor.fetchone()[0]
    print(f"Schema for {table_name}:")
    print(schema)
    print("\n" + "-"*80 + "\n")

conn.close()
