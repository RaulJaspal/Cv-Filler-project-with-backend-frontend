import sqlite3
DB_PATH = 'database/database.db'

def init_db():
    import os
    os.makedirs('database', exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS applications
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                 filename TEXT, question TEXT, answer TEXT)''')
    conn.commit()
    conn.close()

def save_application(filename, question, answer):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO applications (filename, question, answer) VALUES (?, ?, ?)",
              (filename, question, answer))
    conn.commit()
    conn.close()
