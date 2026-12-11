import sqlite3

connect = sqlite3.connect('chatbot.db')
cursor = connect.cursor()

# Create table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone_number INTEGER,
        registration_date INTEGER
    )
''')

cursor.execute(
    "INSERT INTO users (name, phone_number, registration_date) VALUES (?, ?, ?)",
    ("Вася", 1234567890, "12.11.2026")
)

cursor.execute(
    "INSERT INTO users (name, phone_number, registration_date) VALUES (?, ?, ?)",
    ("Ира", 1234567890, "12.11.2026")
)

cursor.execute(
    "INSERT INTO users (name, phone_number, registration_date) VALUES (?, ?, ?)",
    ("Коля", 1234567890, "12.11.2026")
)

connect.commit()

cursor.execute("SELECT * FROM users")
users = cursor.fetchall()
for user in users:
    print(user)

connect.close()