import os
import shutil
import sqlite3
from datetime import datetime

BASE = r"d:\EmTech\mybackend"
DB = os.path.join(BASE, "db.sqlite3")
BACKUP = os.path.join(BASE, "db.sqlite3.bak")

def backup():
    if not os.path.exists(DB):
        raise SystemExit("DB file not found: " + DB)
    if not os.path.exists(BACKUP):
        shutil.copy2(DB, BACKUP)
        print("Backup created:", BACKUP)
    else:
        print("Backup already exists:", BACKUP)

def column_exists(conn, table, column):
    cur = conn.cursor()
    cur.execute(f"PRAGMA table_info('{table}')")
    cols = [r[1] for r in cur.fetchall()]  # cid, name, type, notnull, dflt_value, pk
    return column in cols

def add_column():
    conn = sqlite3.connect(DB)
    try:
        table = "registration_userregistration"
        col = "date_registered"
        if column_exists(conn, table, col):
            print(f"Column '{col}' already exists on {table}. Nothing to do.")
            return
        # Add nullable text column (safe)
        print(f"Adding column '{col}' to table {table} (NULLable TEXT).")
        conn.execute(f"ALTER TABLE {table} ADD COLUMN {col} TEXT")
        conn.commit()
        # Optionally populate NULLs with current UTC timestamp so future migrations don't prompt
        now = datetime.utcnow().replace(microsecond=0).isoformat(sep=' ')
        cur = conn.cursor()
        cur.execute(f"UPDATE {table} SET {col} = ? WHERE {col} IS NULL", (now,))
        updated = cur.rowcount
        conn.commit()
        print(f"Updated {updated} rows setting {col} = {now}")
    finally:
        conn.close()

if __name__ == "__main__":
    backup()
    add_column()
    print("Done. Now try: cd d:\\EmTech\\mybackend && python manage.py migrate")