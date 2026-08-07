import sqlite3
import os
from pprint import pprint

DB_PATH = os.path.join(os.path.dirname(__file__), "nova.db")

def print_records(limit=20):
    if not os.path.exists(DB_PATH):
        print(f"Database not found at {DB_PATH}")
        return
        
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Get total count
    cursor.execute("SELECT COUNT(*) FROM filesystem_index")
    total_records = cursor.fetchone()[0]
    print(f"--- TOTAL RECORDS IN DB: {total_records} ---")
    print(f"--- DISPLAYING FIRST {limit} RECORDS ---")
    
    # Fetch sample records
    cursor.execute("""
        SELECT FILE_NAME, IS_FOLDER, FILE_PATH 
        FROM filesystem_index 
        LIMIT ?
    """, (limit,))
    
    records = cursor.fetchall()
    
    # Simple table print
    print(f"{'TYPE':<10} | {'NAME':<40} | {'PATH'}")
    print("-" * 100)
    for row in records:
        file_type = "FOLDER" if row[1] == 1 else "FILE"
        name = row[0][:37] + "..." if len(row[0]) > 40 else row[0]
        print(f"{file_type:<10} | {name:<40} | {row[2]}")
        
    conn.close()

if __name__ == "__main__":
    print_records(200)
