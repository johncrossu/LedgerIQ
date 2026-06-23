import sqlite3, os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "data", "ledgeriq.db")


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_conn()
    c = conn.cursor()
    # Every item the user creates lives here. 'tag' decides which fixed
    # category (Stock, Expense, Sales Channel, Credit Sale, Credit
    # Settlement, Bad & Damage) it automatically posts to.
    c.execute("""
    CREATE TABLE IF NOT EXISTS items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        tag TEXT NOT NULL,
        channel TEXT,
        price REAL DEFAULT 0,
        opening_stock REAL DEFAULT 0,
        closing_stock REAL DEFAULT 0,
        deleted INTEGER DEFAULT 0,
        created_at TEXT,
        updated_at TEXT
    )""")
    conn.commit()
    conn.close()


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


TAGS = [
    "Stock",
    "Expense",
    "Sales Channel",
    "Credit Sale",
    "Credit Settlement",
    "Bad & Damage",
]

CHANNELS = ["Cash", "POS", "Transfer"]
