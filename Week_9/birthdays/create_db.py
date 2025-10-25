import sqlite3

# Connect to the database
conn = sqlite3.connect('birthdays.db')
cursor = conn.cursor()

# Create the birthdays table
cursor.execute('''
CREATE TABLE IF NOT EXISTS birthdays (
    id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    name TEXT NOT NULL,
    month INTEGER NOT NULL,
    day INTEGER NOT NULL
)
''')

# Insert some sample data
sample_data = [
    ('Harry', 7, 31),
    ('Hermione', 9, 19),
    ('Ron', 3, 1)
]

for name, month, day in sample_data:
    cursor.execute('INSERT INTO birthdays (name, month, day) VALUES (?, ?, ?)', (name, month, day))

# Commit and close
conn.commit()
conn.close()

print("Database created successfully with sample data!")
