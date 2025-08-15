import sqlite3

# Connect to (or create) the database
conn = sqlite3.connect("sales_data.db")
cursor = conn.cursor()

# Create sales table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product TEXT,
    quantity INTEGER,
    price REAL
)
""")

# Insert sample data
sales_data = [
    ("Apple", 30, 1.2),
    ("Banana", 50, 0.8),
    ("Orange", 40, 1.5),
    ("Apple", 20, 1.2),
    ("Banana", 30, 0.8),
    ("Orange", 10, 1.5)
]

cursor.executemany("INSERT INTO sales (product, quantity, price) VALUES (?, ?, ?)", sales_data)

# Commit and close
conn.commit()
conn.close()

print("sales_data.db created successfully with sample data!")
