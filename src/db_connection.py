import sqlite3

def get_connection(db_path: str):
    try:
        conn = sqlite3.connect(db_path)
        return conn
    except sqlite3.Error as e:
        raise Exception(f"Database connection failed: {e}")