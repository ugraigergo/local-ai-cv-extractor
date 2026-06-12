import sqlite3
import json

DB_FILE = "applications.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Applies (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT,
            applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'New',
            extracted_cv_data TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_application(name: str, email: str, ai_data: dict):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO Applies (name, email, extracted_cv_data) VALUES (?, ?, ?)",
        (name, email, json.dumps(ai_data))
    )
    conn.commit()
    conn.close()

def search_in_db(name_query: str):
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Applies WHERE name LIKE ?", (f"%{name_query}%",))
    rows = cursor.fetchall()
    
    results = []
    for row in rows:
        results.append({
            "id": row["id"],
            "name": row["name"],
            "email": row["email"],
            "applied_at": row["applied_at"],
            "status": row["status"],
            "extracted_cv_data": json.loads(row["extracted_cv_data"])
        })
    conn.close()
    return results