import os
import uuid
import sqlite3
from typing import List
from app.database.db import get_connection, init_db
from app.database.queries import INSERT_OR_IGNORE_FILE

BATCH_SIZE = 5000

def get_target_directories() -> List[str]:
    """Retrieve the list of base directories to scan."""
    home_dir = os.path.expanduser("~")
    dirs = [
        os.path.join(home_dir, "Desktop"),
        os.path.join(home_dir, "Documents"),
        os.path.join(home_dir, "Music"),
        os.path.join(home_dir, "Pictures"),
        os.path.join(home_dir, "Videos"),
        "D:\\"
    ]
    return [d for d in dirs if os.path.exists(d)]

def scan_system():
    """Scan target directories and insert their paths & metadata into the SQLite database."""
    init_db()
    conn = get_connection()
    cursor = conn.cursor()
    
    targets = get_target_directories()
    batch = []
    
    for target in targets:
        # Use a stack for fast non-recursive traversal
        stack = [target]
        while stack:
            current_dir = stack.pop()
            try:
                with os.scandir(current_dir) as entries:
                    for entry in entries:
                        try:
                            # entry.stat() is fast as it uses cached data on Windows
                            stat = entry.stat()
                            is_dir = entry.is_dir()
                            
                            batch.append((
                                str(uuid.uuid4()),
                                entry.name,
                                stat.st_ctime,
                                stat.st_mtime,
                                entry.path,
                                1 if is_dir else 0
                            ))
                            
                            if is_dir:
                                stack.append(entry.path)
                                
                        except (PermissionError, FileNotFoundError, OSError):
                            continue
                            
                        if len(batch) >= BATCH_SIZE:
                            cursor.executemany(INSERT_OR_IGNORE_FILE, batch)
                            conn.commit()
                            batch.clear()
            except (PermissionError, FileNotFoundError, OSError):
                continue
                
    # Insert any remaining records
    if batch:
        cursor.executemany(INSERT_OR_IGNORE_FILE, batch)
        conn.commit()

    conn.close()

if __name__ == "__main__":
    print("Starting file system scan...")
    scan_system()
    print("Scan completed successfully!")
