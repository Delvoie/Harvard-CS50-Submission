from cs50 import SQL

# Connect to database
db = SQL("sqlite:///finance.db")

# Create transactions table
db.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        symbol TEXT NOT NULL,
        shares INTEGER NOT NULL,
        price REAL NOT NULL,
        transaction_type TEXT NOT NULL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
""")

# Create indexes
db.execute("CREATE INDEX IF NOT EXISTS idx_transactions_user_id ON transactions(user_id)")
db.execute("CREATE INDEX IF NOT EXISTS idx_transactions_symbol ON transactions(symbol)")
db.execute("CREATE INDEX IF NOT EXISTS idx_transactions_user_symbol ON transactions(user_id, symbol)")

print("Database schema updated successfully!")
