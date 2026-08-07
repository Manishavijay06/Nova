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
        os.path.join(home_dir, "Downloads")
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
        # Use os.walk for recursive bottom-up / top-down directory traversal
        # followlinks=True is critical on Windows to travel through junctions like 'My Music'
        for root, dirs, files in os.walk(target, followlinks=True):
            # 1. Store the current folder's path (root) 
            try:
                stat_root = os.stat(root)
                batch.append((
                    str(uuid.uuid4()),
                    os.path.basename(root) or root,  # Fallback to full root if it has no basename (like D:\)
                    stat_root.st_ctime,
                    stat_root.st_mtime,
                    root,
                    1
                ))
            except (PermissionError, FileNotFoundError, OSError):
                pass
                
            # 2. Store all files within the current folder
            for f in files:
                file_path = os.path.join(root, f)
                try:
                    stat = os.stat(file_path)
                    batch.append((
                        str(uuid.uuid4()),
                        f,
                        stat.st_ctime,
                        stat.st_mtime,
                        file_path,
                        0
                    ))
                except (PermissionError, FileNotFoundError, OSError):
                    continue

            # Batch insert to DB
            if len(batch) >= BATCH_SIZE:
                cursor.executemany(INSERT_OR_IGNORE_FILE, batch)
                conn.commit()
                batch.clear()
                
    # Insert any remaining records
    if batch:
        cursor.executemany(INSERT_OR_IGNORE_FILE, batch)
        conn.commit()

    conn.close()

if __name__ == "__main__":
    print("Starting file system scan...")
    scan_system()
    print("Scan completed successfully!")
