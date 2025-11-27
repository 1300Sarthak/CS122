import sqlite3
import os


# database file name
DB_FILE = "messages.db"


def get_db_connection():
    """Create and return a database connection."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row  # allows accessing columns by name
    return conn


def init_db():
    """Initialize the database and create the messages table if it doesn't exist."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # create messages table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT
        )
    ''')
    
    conn.commit()
    conn.close()


def add_message(text):
    """Add a new message to the database."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('INSERT INTO messages (text) VALUES (?)', (text,))
    
    conn.commit()
    conn.close()


def get_all_messages():
    """Retrieve all messages from the database."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM messages ORDER BY id DESC')
    messages = cursor.fetchall()
    
    conn.close()
    return messages

