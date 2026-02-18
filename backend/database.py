import sqlite3

DB = "hashes.db"

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS tools(
        tool_id TEXT PRIMARY KEY,
        hash TEXT
    )
    """)
    conn.commit()
    conn.close()

def get_hash(tool_id):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT hash FROM tools WHERE tool_id=?", (tool_id,))
    row = c.fetchone()
    conn.close()
    return row[0] if row else None

def store_hash(tool_id, hash_value):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("REPLACE INTO tools(tool_id, hash) VALUES(?,?)",
              (tool_id, hash_value))
    conn.commit()
    conn.close()
