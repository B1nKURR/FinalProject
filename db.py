import sqlite3
from datetime import date

def connect():
    return sqlite3.connect("eco_bot.db")

def create_table():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS actions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        action_text TEXT,
        action_date TEXT
    )
    """)

    conn.commit()
    conn.close()

def add_action(user_id, text):
    conn = connect()
    cur = conn.cursor()

    today = str(date.today())

    cur.execute("INSERT INTO actions (user_id, action_text, action_date) VALUES (?, ?, ?)",
                (user_id, text, today))

    conn.commit()
    conn.close()

def get_today(user_id):
    conn = connect()
    cur = conn.cursor()

    today = str(date.today())

    cur.execute("SELECT action_text FROM actions WHERE user_id = ? AND action_date = ?",
                (user_id, today))

    rows = cur.fetchall()

    conn.close()
    return rows


