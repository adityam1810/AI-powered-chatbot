import sqlite3

def init_db():
    conn = sqlite3.connect("chatbot_logs.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS logs (
                  id INTEGER PRIMARY KEY AUTOINCREMENT,
                  user_id TEXT,
                  question TEXT,
                  response TEXT,
                  timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)''')
    conn.commit()
    conn.close()

def log_interaction(user_id, question, response):
    conn = sqlite3.connect("chatbot_logs.db")
    c = conn.cursor()
    c.execute("INSERT INTO logs (user_id, question, response) VALUES (?, ?, ?)",
              (user_id, question, response))
    conn.commit()
    conn.close()
