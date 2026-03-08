import sqlite3

DB_NAME = "database.db"

# Initialize database and table
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS passwords(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            password TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

# Save hashed password into database
def save_password(hashed_password):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    # Ensure table exists
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS passwords(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            password TEXT NOT NULL
        )
    """)
    cursor.execute("INSERT INTO passwords(password) VALUES (?)", (hashed_password,))
    conn.commit()
    conn.close()

# Fetch all passwords (for displaying in GUI)
def get_all_passwords():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM passwords ORDER BY id ASC")
    data = cursor.fetchall()
    conn.close()
    return data

# Delete all passwords (optional utility function)
def clear_passwords():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM passwords")
    conn.commit()
    conn.close()

# Initialize DB at import
init_db()