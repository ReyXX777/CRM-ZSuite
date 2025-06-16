 # database/db_manager.py

import sqlite3

def initialize_database(db_path="restaurant_crm.db", schema_path="database/schema.sql"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    with open(schema_path, 'r') as f:
        cursor.executescript(f.read())

    conn.commit()
    conn.close()

