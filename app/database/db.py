import sqlite3
import os
from .schema import CREATE_FILESYSTEM_TABLE

DB_PATH = os.path.join(os.path.dirname(__file__), "nova.db")

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(CREATE_FILESYSTEM_TABLE)
    conn.commit()
    conn.close()
