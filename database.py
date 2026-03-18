# Import SQLite library (already built into Python)
import sqlite3

print("--- Initializing Database Engine ---")

# 1️⃣ Create connection to database
# Agar file exist nahi karegi to Python automatically new database bana dega
conn = sqlite3.connect('company.db')

# Cursor database ke andar commands run karne ke liye use hota hai
cursor = conn.cursor()

# 2️⃣ Create table (Excel sheet jaisa structure)
cursor.execute('''
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY,
        name TEXT,
        email TEXT,
        bought_product BOOLEAN
    )
''')

# 3️⃣ Insert data into table
cursor.execute(
    "INSERT INTO customers (name, email, bought_product) VALUES ('Ali', 'ali@test.com', 1)"
)

cursor.execute(
    "INSERT INTO customers (name, email, bought_product) VALUES ('Sara', 'sara@test.com', 0)"
)

# Save changes permanently
conn.commit()

# 4️⃣ Fetch data from database
print("\nFetching data from the permanent database:")

cursor.execute("SELECT * FROM customers")

rows = cursor.fetchall()

# Print every row
for row in rows:
    print(row)

# Close database connection
conn.close()

print("\n✅ Database operation complete and data saved permanently.")