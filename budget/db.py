import sqlite3, os
from pathlib import Path

# Storing the DB in ~/.budget.db means it persists across terminal sessions and works no
# matter what directory you run the CLI from.

DB_path = Path.home() / '.budget.db'

def get_conn():
    conn = sqlite3.connect(DB_path)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_conn() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS transactions(
                    id       INTEGER PRIMARY KEY AUTOINCREMENT,
                    amount   REAL NOT NULL,
                    category TEXT NOT NULL,
                     note    TEXT,
                     date    TEXT NOT NULL
            )
        ''')

CATEGORIES = ['salary', 'freelance', 'investment', 'food', 'transport',
    'rent', 'utilities', 'entertainment', 'health', 'medicine', 'fees'
    'other'
]