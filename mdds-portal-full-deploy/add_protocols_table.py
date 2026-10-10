import sqlite3
import os

DB_FILE = os.path.join(os.path.dirname(__file__), 'assignments.db')

conn = sqlite3.connect(DB_FILE)
c = conn.cursor()
c.execute('''
CREATE TABLE IF NOT EXISTS protocols (
    client_id TEXT PRIMARY KEY,
    settings_json TEXT,
    last_updated DATETIME DEFAULT CURRENT_TIMESTAMP
)
''')
conn.commit()
conn.close()
print("Table 'protocols' created successfully.")
