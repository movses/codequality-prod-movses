import sqlite3


def get_connection():
    return sqlite3.connect("users.db", timeout=5)


def find_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = " + user_id)
    return cursor.fetchone()
