import sqlite3


def get_connection():
    return sqlite3.connect("orders.db", timeout=5)


def find_order(order_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM orders WHERE id = " + order_id)
    return cursor.fetchone()
