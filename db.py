import sqlite3
from pathlib import Path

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

DB_DIR = Path(__file__).resolve().parent / "database"
DB_DIR.mkdir(exist_ok=True)
DB_NAME = DB_DIR / "ChatBot.db"

def create_table():
    """
    create the application table.

    Columns:
        id: Unique application identifier.
        telegram_id: Telegram user ID.
        name: user's name.
        phone: user's phone number.
        date: registration date.
    """

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            telegram_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            date TEXT NOT NULL
        )
    """)

def save_application(telegram_id, name, phone, date):
    """
    Save a users applications
    
    Args: 
        id: Unique application identifier.
        telegram_id: Telegram user ID.
        name: user's name.
        phone: user's phone number.
        date: registration date.

    Process:
        Insert application data into the "applications" table.
    """
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSENT INTO applications
        (telegram_id, name, phone, date)
        VALUES (?, ?, ?, ?)
        """, (telegram_id, name, phone, date)
    )
    
    connection.commit()
    connection.close()
