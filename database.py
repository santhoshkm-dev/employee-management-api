import sqlite3

def get_connection():
    return sqlite3.connect("employee.db")


def create_table():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        role TEXT,
        salary INTEGER
    )
    """)

    conn.commit()
    conn.close()